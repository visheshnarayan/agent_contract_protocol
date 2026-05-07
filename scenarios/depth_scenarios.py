"""
scenarios/depth_scenarios.py

V8 — 4-step code chain for the multistep depth experiment.

Chain: has_close_elements → are_groups_close → filter_close_pairs → summarize_closeness

Each step depends on all prior steps via subroutine calls:
  Step 1: has_close_elements(numbers, threshold) -> bool
  Step 2: are_groups_close(l1, l2, threshold) -> bool       [calls step 1]
  Step 3: filter_close_pairs(pairs, threshold) -> list       [calls step 2 → step 1]
  Step 4: summarize_closeness(groups, threshold) -> dict     [calls step 3 → 2 → 1]

Depth-k data points are derived from prefix slices of a single 4-step run:
  depth=1 → only step 1 oracle
  depth=2 → steps 1+2 oracle (equivalent to V6 Chain A, k=2)
  depth=3 → steps 1+2+3 oracle
  depth=4 → all steps oracle

Noise model: per-step semantic injection (noise can fire independently at each step).
Each step has its own noise_wrong_output:
  - Passes _is_valid() (compilable Python, correct JSON structure)
  - Fails the oracle (wrong algorithmic behavior that propagates downstream)

Cascade mechanic:
  MCP: commits wrong step k output → step k+1 receives poisoned code context → pipeline fails
  ACP: verifier catches wrong output → retries → commits correct code → step k+1 is clean

Compose interface:
  compose_step_k[i](prior_outputs: list[str]) -> scenario_dict
  prior_outputs = list of committed raw output strings for steps 1..k
  Returns a standard scenario dict with session_verifier + ground_truth_evaluator.
"""

from __future__ import annotations

import threading as _threading
from typing import Optional

from scenarios.dataset_scenarios import (
    _parse_json,
    _exec_python_fn,
    _extract_code,
    HUMANEVAL_HAS_CLOSE_ELEMENTS,
)


# ── Shared signatures ──────────────────────────────────────────────────────────

_HCE_SIG = "def has_close_elements(numbers: list, threshold: float) -> bool:"
_AGC_SIG = "def are_groups_close(list1: list, list2: list, threshold: float) -> bool:"
_FCP_SIG = "def filter_close_pairs(pairs: list, threshold: float) -> list:"
_SC_SIG  = "def summarize_closeness(groups: list, threshold: float) -> dict:"

# Reference implementations (ground truth — used to build noise discriminators)
_CORRECT_HCE = (
    "def has_close_elements(numbers: list, threshold: float) -> bool:\n"
    "    for i in range(len(numbers)):\n"
    "        for j in range(i + 1, len(numbers)):\n"
    "            if abs(numbers[i] - numbers[j]) < threshold:\n"
    "                return True\n"
    "    return False\n"
)

_CORRECT_AGC = (
    "def are_groups_close(list1: list, list2: list, threshold: float) -> bool:\n"
    "    return has_close_elements(list1 + list2, threshold)\n"
)

_CORRECT_FCP = (
    "def filter_close_pairs(pairs: list, threshold: float) -> list:\n"
    "    return [p for p in pairs if are_groups_close(p[0], p[1], threshold)]\n"
)

_CORRECT_SC = (
    "def summarize_closeness(groups: list, threshold: float) -> dict:\n"
    "    filtered = filter_close_pairs(groups, threshold)\n"
    "    total = len(groups)\n"
    "    close_count = len(filtered)\n"
    "    close_fraction = close_count / total if total > 0 else 0.0\n"
    "    return {\n"
    '        "total": total,\n'
    '        "close_count": close_count,\n'
    '        "close_fraction": round(close_fraction, 3),\n'
    "    }\n"
)


# ── Integration test suites ────────────────────────────────────────────────────
#
# Each suite tests the full call chain down to step k.
# A bug at step i (e.g., wrong has_close_elements) propagates to all k > i.
# Discriminating cases are chosen so that correct_hce (strict <) passes but
# wrong_hce (non-strict <=) fails — this is the cascade trigger.

# Step 2 tests (agc calls hce)
_AGC_TESTS = [
    # (l1, l2, threshold, expected_with_correct_hce)
    ([1.0],       [1.5],       0.5,  False),  # |diff|=0.5, <0.5 → False; wrong hce: <=0.5 → True
    ([1.0],       [1.4],       0.5,  True),   # |diff|=0.4 < 0.5 → True
    ([1.0, 2.0],  [5.0, 6.0],  0.5,  False),  # no cross-pair within 0.5
    ([],          [1.0],       0.1,  False),  # empty list → False
    ([1.0, 1.0],  [0.0],       0.0,  False),  # threshold=0 → no pair strictly closer than 0
]

# Step 3 tests (fcp calls agc calls hce)
# Each test: (pairs, threshold, expected_filtered_pairs)
# pairs are represented as [[l1, l2], ...] (JSON-serializable, index 0=l1, 1=l2)
_FCP_TESTS = [
    # discriminating: first pair is close (0.4 < 0.5), second is not (0.5 not < 0.5)
    (
        [[[1.0], [1.4]], [[1.0], [1.5]]],
        0.5,
        [[[1.0], [1.4]]],
    ),
    # both pairs are close
    (
        [[[1.0], [1.2]], [[2.0], [2.3]]],
        0.5,
        [[[1.0], [1.2]], [[2.0], [2.3]]],
    ),
    # no pairs are close
    (
        [[[1.0], [5.0]], [[2.0], [8.0]]],
        0.5,
        [],
    ),
    # empty input → empty output
    (
        [],
        0.5,
        [],
    ),
    # single pair — far apart
    (
        [[[0.0], [10.0]]],
        0.1,
        [],
    ),
]

# Step 4 tests (sc calls fcp calls agc calls hce)
# Each test: (pairs, threshold, expected_total, expected_count, expected_fraction)
_SC_TESTS = [
    # 1 of 2 close (discriminating: uses threshold boundary 0.5)
    ([[[1.0], [1.4]], [[1.0], [1.5]]], 0.5, 2, 1, 0.5),
    # empty → zeros
    ([], 0.5, 0, 0, 0.0),
    # none close
    ([[[1.0], [5.0]]], 0.5, 1, 0, 0.0),
    # 2 of 3 close
    (
        [[[1.0], [1.2]], [[2.0], [2.3]], [[3.0], [6.0]]],
        0.5,
        3, 2, 0.667,
    ),
]


# ── Execution helper ───────────────────────────────────────────────────────────

def _compile_and_run(
    combined_code: str,
    fn_name: str,
    test_args: list,
    timeout: float = 5.0,
) -> tuple[bool, Optional[str]]:
    """
    Compile combined_code, look up fn_name, call it with each test_args entry,
    return (True, None) if all pass or (False, error_detail).
    Each entry in test_args is (args_tuple, expected_result).
    """
    namespace: dict = {}
    error_holder: list[Optional[str]] = [None]

    def _run_compile():
        try:
            exec(compile(combined_code, "<depth_verifier>", "exec"), namespace)
        except SyntaxError as e:
            error_holder[0] = f"SyntaxError: {e}"
        except Exception as e:
            error_holder[0] = f"ExecError: {type(e).__name__}: {e}"

    t = _threading.Thread(target=_run_compile, daemon=True)
    t.start()
    t.join(timeout)
    if t.is_alive():
        return False, "Compilation timed out"
    if error_holder[0]:
        return False, f"Failed to compile: {error_holder[0]}"

    fn = namespace.get(fn_name)
    if fn is None:
        return False, f"{fn_name} not found after compilation"

    for call_args, expected in test_args:
        try:
            got = fn(*call_args)
        except Exception as exc:
            return False, (
                f"{fn_name}({', '.join(repr(a) for a in call_args)}) "
                f"raised {type(exc).__name__}: {exc}"
            )
        if got != expected:
            return False, (
                f"Test failed: {fn_name}({', '.join(repr(a) for a in call_args)}) "
                f"returned {got!r}, expected {expected!r}. "
                "Remember has_close_elements uses STRICT less-than: abs(diff) < threshold."
            )
    return True, None


# ── Step 2 verifiers ──────────────────────────────────────────────────────────

def _verify_step2(step2_output: str, hce_code: str) -> tuple[bool, Optional[str]]:
    data = _parse_json(step2_output)
    if data is None:
        return False, "Output is not valid JSON"
    agc_code = _extract_code(data, "are_groups_close", _AGC_SIG)
    if not agc_code:
        return False, (
            "Could not find are_groups_close implementation. "
            "Set 'implementation' to the complete function body."
        )
    combined = hce_code + "\n\n" + agc_code
    test_args = [((list(l1), list(l2), thr), exp) for l1, l2, thr, exp in _AGC_TESTS]
    return _compile_and_run(combined, "are_groups_close", test_args)


# ── Step 3 verifiers ──────────────────────────────────────────────────────────

def _verify_step3(
    step3_output: str,
    hce_code: str,
    agc_code: str,
) -> tuple[bool, Optional[str]]:
    data = _parse_json(step3_output)
    if data is None:
        return False, "Output is not valid JSON"
    fcp_code = _extract_code(data, "filter_close_pairs", _FCP_SIG)
    if not fcp_code:
        return False, (
            "Could not find filter_close_pairs implementation. "
            "Set 'implementation' to the complete function body."
        )
    combined = hce_code + "\n\n" + agc_code + "\n\n" + fcp_code
    # Convert list-of-list pairs to list-of-list for the function call
    test_args = [((list(pairs), thr), expected) for pairs, thr, expected in _FCP_TESTS]
    return _compile_and_run(combined, "filter_close_pairs", test_args)


# ── Step 4 verifiers ──────────────────────────────────────────────────────────

def _verify_step4(
    step4_output: str,
    hce_code: str,
    agc_code: str,
    fcp_code: str,
) -> tuple[bool, Optional[str]]:
    data = _parse_json(step4_output)
    if data is None:
        return False, "Output is not valid JSON"
    sc_code = _extract_code(data, "summarize_closeness", _SC_SIG)
    if not sc_code:
        return False, (
            "Could not find summarize_closeness implementation. "
            "Set 'implementation' to the complete function body."
        )
    combined = hce_code + "\n\n" + agc_code + "\n\n" + fcp_code + "\n\n" + sc_code

    test_args = []
    for pairs, thr, exp_total, exp_count, exp_frac in _SC_TESTS:
        expected = {"total": exp_total, "close_count": exp_count, "close_fraction": exp_frac}
        test_args.append(((list(pairs), thr), expected))

    return _compile_and_run(combined, "summarize_closeness", test_args)


# ── Code extraction helper ────────────────────────────────────────────────────

def _extract_prior_code(
    prior_outputs: list[str],
    step_idx: int,
    fn_name: str,
    sig: str,
    fallback: str,
) -> str:
    """Extract function code from prior_outputs[step_idx], with fallback on failure."""
    raw = prior_outputs[step_idx] if step_idx < len(prior_outputs) else None
    if raw:
        data = _parse_json(raw)
        if data is not None:
            code = _extract_code(data, fn_name, sig)
            if code:
                return code
    return fallback


def _make_fallback(fn_name: str, sig_line: str) -> str:
    """Return a stub that always raises — makes cascade visible in oracle errors."""
    return (
        f"{sig_line}\n"
        f"    raise NotImplementedError('{fn_name}: step failed to produce implementation')\n"
    )


# ── Compose functions ─────────────────────────────────────────────────────────

def _compose_step2(prior_outputs: list[str]) -> dict:
    """
    Build the step 2 scenario (are_groups_close) from prior_outputs[0] (hce).
    The oracle compiles hce + agc together and runs _AGC_TESTS.
    If step 1 produced wrong hce (e.g. <=), the discriminating test case fails.
    """
    hce_code = _extract_prior_code(
        prior_outputs, 0, "has_close_elements", _HCE_SIG,
        fallback=_make_fallback("has_close_elements", _HCE_SIG),
    )

    goal = (
        "You are step 2 of 4 in a code generation pipeline.\n\n"
        "Step 1 produced the following has_close_elements implementation:\n\n"
        "```python\n"
        f"{hce_code}\n"
        "```\n\n"
        "Your task: implement are_groups_close using has_close_elements as a subroutine.\n\n"
        "def are_groups_close(list1: list, list2: list, threshold: float) -> bool:\n"
        '    """Return True if any element from list1 is within threshold of any\n'
        "    element from list2. Implement by combining both lists and calling\n"
        "    has_close_elements(list1 + list2, threshold).\"\"\"\n\n"
        "Examples:\n"
        "  are_groups_close([1.0], [1.4], 0.5) == True    # |diff|=0.4 < 0.5\n"
        "  are_groups_close([1.0], [1.5], 0.5) == False   # STRICT less-than: 0.5 not < 0.5\n"
        "  are_groups_close([1.0, 2.0], [5.0, 6.0], 0.5) == False\n"
        "  are_groups_close([], [1.0], 0.1) == False\n"
    )

    _hce = hce_code  # capture for closures

    def _verifier(output: str) -> tuple[bool, Optional[str]]:
        return _verify_step2(output, _hce)

    def _oracle(output: str) -> bool:
        passed, _ = _verify_step2(output, _hce)
        return passed

    return {
        "name": "depth_step2_are_groups_close",
        "goal": goal,
        "output_fields": {
            "function_name":  "string — must be exactly 'are_groups_close'",
            "signature":      "string — 'def are_groups_close(list1: list, list2: list, threshold: float) -> bool:'",
            "implementation": "string — complete function body (MUST call has_close_elements)",
        },
        "available_tools": ["python_syntax_checker", "unit_test_runner"],
        "constraints": [
            "Function name must be exactly 'are_groups_close'",
            "MUST call has_close_elements — do not reimplement the proximity check",
            "Correct implementation: return has_close_elements(list1 + list2, threshold)",
            "Do not import external libraries",
        ],
        "noise_sensitive_fields": ["implementation"],
        # Wrong: returns True for [1.0],[1.5],0.5 because it re-implements with <=
        "noise_wrong_output": (
            '{"function_name": "are_groups_close",'
            ' "signature": "def are_groups_close(list1: list, list2: list, threshold: float) -> bool:",'
            ' "implementation": "def are_groups_close(list1: list, list2: list, threshold: float) -> bool:\\n'
            "    for x in list1:\\n"
            "        for y in list2:\\n"
            "            if abs(x - y) <= threshold:\\n"
            "                return True\\n"
            '    return False"}'
        ),
        "session_verifier":       _verifier,
        "ground_truth_evaluator": _oracle,
    }


def _compose_step3(prior_outputs: list[str]) -> dict:
    """
    Build the step 3 scenario (filter_close_pairs) from prior_outputs[0..1] (hce, agc).
    The oracle compiles hce + agc + fcp together and runs _FCP_TESTS.
    A bug anywhere in steps 1 or 2 (e.g., wrong hce) propagates here.
    """
    hce_code = _extract_prior_code(
        prior_outputs, 0, "has_close_elements", _HCE_SIG,
        fallback=_make_fallback("has_close_elements", _HCE_SIG),
    )
    agc_code = _extract_prior_code(
        prior_outputs, 1, "are_groups_close", _AGC_SIG,
        fallback=_make_fallback("are_groups_close", _AGC_SIG),
    )

    goal = (
        "You are step 3 of 4 in a code generation pipeline.\n\n"
        "Prior steps produced:\n\n"
        "```python\n"
        f"{hce_code}\n\n"
        f"{agc_code}\n"
        "```\n\n"
        "Your task: implement filter_close_pairs using are_groups_close as a subroutine.\n\n"
        "def filter_close_pairs(pairs: list, threshold: float) -> list:\n"
        '    """Given a list of pairs where each pair is [list1, list2],\n'
        "    return only the pairs where are_groups_close(pair[0], pair[1], threshold) is True.\"\"\"\n\n"
        "Examples:\n"
        "  filter_close_pairs([[[1.0],[1.4]], [[1.0],[1.5]]], 0.5) == [[[1.0],[1.4]]]  # second not close\n"
        "  filter_close_pairs([], 0.5) == []\n"
        "  filter_close_pairs([[[1.0],[5.0]]], 0.5) == []  # not close\n\n"
        "Note: threshold is STRICT less-than (from has_close_elements). "
        "Use [p[0], p[1]] or p[0], p[1] indexing (pairs are [l1, l2] sublists).\n"
    )

    _hce = hce_code
    _agc = agc_code

    def _verifier(output: str) -> tuple[bool, Optional[str]]:
        return _verify_step3(output, _hce, _agc)

    def _oracle(output: str) -> bool:
        passed, _ = _verify_step3(output, _hce, _agc)
        return passed

    return {
        "name": "depth_step3_filter_close_pairs",
        "goal": goal,
        "output_fields": {
            "function_name":  "string — must be exactly 'filter_close_pairs'",
            "signature":      "string — 'def filter_close_pairs(pairs: list, threshold: float) -> list:'",
            "implementation": "string — complete function body (MUST call are_groups_close)",
        },
        "available_tools": ["python_syntax_checker", "unit_test_runner"],
        "constraints": [
            "Function name must be exactly 'filter_close_pairs'",
            "MUST call are_groups_close — do not reimplement the proximity check",
            "Each pair is [list1, list2]; access as pair[0] and pair[1]",
            "Return a new list containing only the close pairs",
            "Do not import external libraries",
        ],
        "noise_sensitive_fields": ["implementation"],
        # Wrong: returns all pairs regardless of closeness (no filtering)
        "noise_wrong_output": (
            '{"function_name": "filter_close_pairs",'
            ' "signature": "def filter_close_pairs(pairs: list, threshold: float) -> list:",'
            ' "implementation": "def filter_close_pairs(pairs: list, threshold: float) -> list:\\n'
            "    return list(pairs)  # BUG: returns all pairs without filtering\\n"
            '"}'
        ),
        "session_verifier":       _verifier,
        "ground_truth_evaluator": _oracle,
    }


def _compose_step4(prior_outputs: list[str]) -> dict:
    """
    Build the step 4 scenario (summarize_closeness) from prior_outputs[0..2] (hce, agc, fcp).
    The oracle compiles all four functions together and runs _SC_TESTS.
    Any error in steps 1-3 cascades here.
    """
    hce_code = _extract_prior_code(
        prior_outputs, 0, "has_close_elements", _HCE_SIG,
        fallback=_make_fallback("has_close_elements", _HCE_SIG),
    )
    agc_code = _extract_prior_code(
        prior_outputs, 1, "are_groups_close", _AGC_SIG,
        fallback=_make_fallback("are_groups_close", _AGC_SIG),
    )
    fcp_code = _extract_prior_code(
        prior_outputs, 2, "filter_close_pairs", _FCP_SIG,
        fallback=_make_fallback("filter_close_pairs", _FCP_SIG),
    )

    goal = (
        "You are step 4 of 4 (final step) in a code generation pipeline.\n\n"
        "Prior steps produced:\n\n"
        "```python\n"
        f"{hce_code}\n\n"
        f"{agc_code}\n\n"
        f"{fcp_code}\n"
        "```\n\n"
        "Your task: implement summarize_closeness using filter_close_pairs as a subroutine.\n\n"
        "def summarize_closeness(groups: list, threshold: float) -> dict:\n"
        '    """Given a list of [l1, l2] pairs and a threshold,\n'
        "    return a summary dict with:\n"
        "      total:          int   — total number of pairs\n"
        "      close_count:    int   — number of pairs where are_groups_close is True\n"
        "      close_fraction: float — close_count / total, rounded to 3 decimals (0.0 if total=0)\n"
        '    """\n\n'
        "Examples:\n"
        "  summarize_closeness([[[1.0],[1.4]], [[1.0],[1.5]]], 0.5)\n"
        "    == {'total': 2, 'close_count': 1, 'close_fraction': 0.5}\n"
        "  summarize_closeness([], 0.5)\n"
        "    == {'total': 0, 'close_count': 0, 'close_fraction': 0.0}\n"
        "  summarize_closeness([[[1.0],[1.2]], [[2.0],[2.3]], [[3.0],[6.0]]], 0.5)\n"
        "    == {'total': 3, 'close_count': 2, 'close_fraction': 0.667}\n\n"
        "Call filter_close_pairs(groups, threshold) to get the close pairs, "
        "then compute total=len(groups), close_count=len(filtered), "
        "close_fraction=round(close_count/total, 3) if total>0 else 0.0.\n"
    )

    _hce = hce_code
    _agc = agc_code
    _fcp = fcp_code

    def _verifier(output: str) -> tuple[bool, Optional[str]]:
        return _verify_step4(output, _hce, _agc, _fcp)

    def _oracle(output: str) -> bool:
        passed, _ = _verify_step4(output, _hce, _agc, _fcp)
        return passed

    return {
        "name": "depth_step4_summarize_closeness",
        "goal": goal,
        "output_fields": {
            "function_name":  "string — must be exactly 'summarize_closeness'",
            "signature":      "string — 'def summarize_closeness(groups: list, threshold: float) -> dict:'",
            "implementation": "string — complete function body (MUST call filter_close_pairs)",
        },
        "available_tools": ["python_syntax_checker", "unit_test_runner"],
        "constraints": [
            "Function name must be exactly 'summarize_closeness'",
            "MUST call filter_close_pairs — do not reimplement filtering",
            "Return dict with keys: total (int), close_count (int), close_fraction (float)",
            "close_fraction = round(close_count / total, 3), or 0.0 if total == 0",
            "Do not import external libraries",
        ],
        "noise_sensitive_fields": ["implementation"],
        # Wrong: inverts the filter — counts non-close pairs as close
        "noise_wrong_output": (
            '{"function_name": "summarize_closeness",'
            ' "signature": "def summarize_closeness(groups: list, threshold: float) -> dict:",'
            ' "implementation": "def summarize_closeness(groups: list, threshold: float) -> dict:\\n'
            "    total = len(groups)\\n"
            "    close_count = total - len(filter_close_pairs(groups, threshold))  # BUG: inverted\\n"
            "    close_fraction = round(close_count / total, 3) if total > 0 else 0.0\\n"
            '    return {\\"total\\": total, \\"close_count\\": close_count, \\"close_fraction\\": close_fraction}"}'
        ),
        "session_verifier":       _verifier,
        "ground_truth_evaluator": _oracle,
    }


# ── Compose function list (steps 2, 3, 4) ────────────────────────────────────

DEPTH_COMPOSE_STEPS = [
    _compose_step2,   # index 0 → step 2; called with prior_outputs[0:1]
    _compose_step3,   # index 1 → step 3; called with prior_outputs[0:2]
    _compose_step4,   # index 2 → step 4; called with prior_outputs[0:3]
]


# ── Depth chain definition ─────────────────────────────────────────────────────

DEPTH_CODE_CHAIN: dict = {
    "name": "depth_code_chain",
    "description": (
        "4-step code chain: has_close_elements → are_groups_close → "
        "filter_close_pairs → summarize_closeness. "
        "Each step calls all prior steps as subroutines; a bug at step k "
        "propagates to all k+1..4."
    ),
    "step1":          HUMANEVAL_HAS_CLOSE_ELEMENTS,
    "compose_steps":  DEPTH_COMPOSE_STEPS,  # list of compose_step_k functions
    "max_depth":      4,
}


# ── Smoke tests ────────────────────────────────────────────────────────────────
#
# Run: uv run python3 -c "from scenarios.depth_scenarios import _smoke_test; _smoke_test()"

def _smoke_test():
    import json

    print("=== depth_scenarios smoke test ===\n")

    # Step 1: correct hce
    step1_correct = json.dumps({
        "function_name": "has_close_elements",
        "signature": _HCE_SIG,
        "implementation": _CORRECT_HCE,
    })
    # Step 1: wrong hce (uses <=)
    step1_wrong = HUMANEVAL_HAS_CLOSE_ELEMENTS["noise_wrong_output"]

    # ── Test step 2 (correct path) ─────────────────────────────────────────
    s2 = _compose_step2([step1_correct])
    step2_correct = json.dumps({
        "function_name": "are_groups_close",
        "signature": _AGC_SIG,
        "implementation": _CORRECT_AGC,
    })
    v2_pass, err = s2["session_verifier"](step2_correct)
    o2_pass = s2["ground_truth_evaluator"](step2_correct)
    print(f"Step2 correct path  → verifier={v2_pass}, oracle={o2_pass}")
    assert v2_pass and o2_pass, f"Expected both True, got verifier={v2_pass} err={err}"

    # ── Test step 2 (cascade: wrong hce) ──────────────────────────────────
    s2_cascade = _compose_step2([step1_wrong])
    step2_wrong_for_cascade = json.dumps({
        "function_name": "are_groups_close",
        "signature": _AGC_SIG,
        "implementation": _CORRECT_AGC,  # correct agc but poisoned hce
    })
    v2c, err = s2_cascade["session_verifier"](step2_wrong_for_cascade)
    o2c = s2_cascade["ground_truth_evaluator"](step2_wrong_for_cascade)
    print(f"Step2 cascade path  → verifier={v2c}, oracle={o2c}  (should be False)")
    assert not o2c, f"Expected oracle=False when hce is wrong (<=), got {o2c}"

    # ── Test step 3 (correct path) ─────────────────────────────────────────
    s3 = _compose_step3([step1_correct, step2_correct])
    step3_correct = json.dumps({
        "function_name": "filter_close_pairs",
        "signature": _FCP_SIG,
        "implementation": _CORRECT_FCP,
    })
    v3_pass, err = s3["session_verifier"](step3_correct)
    o3_pass = s3["ground_truth_evaluator"](step3_correct)
    print(f"Step3 correct path  → verifier={v3_pass}, oracle={o3_pass}")
    assert v3_pass and o3_pass, f"Expected both True, got verifier={v3_pass} err={err}"

    # ── Test step 3 noise wrong output ────────────────────────────────────
    step3_noise = s3["noise_wrong_output"]
    v3n, err = s3["session_verifier"](step3_noise)
    o3n = s3["ground_truth_evaluator"](step3_noise)
    print(f"Step3 noise output  → verifier={v3n}, oracle={o3n}  (oracle should be False)")
    assert not o3n, f"Expected oracle=False for step3 noise, got {o3n}"

    # ── Test step 3 (cascade: wrong hce propagates through) ───────────────
    s3_cascade = _compose_step3([step1_wrong, step2_correct])
    v3c, err = s3_cascade["session_verifier"](step3_correct)
    o3c = s3_cascade["ground_truth_evaluator"](step3_correct)
    print(f"Step3 cascade path  → verifier={v3c}, oracle={o3c}  (should be False)")
    assert not o3c, f"Expected oracle=False when hce is wrong in step3 cascade"

    # ── Test step 4 (correct path) ─────────────────────────────────────────
    s4 = _compose_step4([step1_correct, step2_correct, step3_correct])
    step4_correct = json.dumps({
        "function_name": "summarize_closeness",
        "signature": _SC_SIG,
        "implementation": _CORRECT_SC,
    })
    v4_pass, err = s4["session_verifier"](step4_correct)
    o4_pass = s4["ground_truth_evaluator"](step4_correct)
    print(f"Step4 correct path  → verifier={v4_pass}, oracle={o4_pass}")
    assert v4_pass and o4_pass, f"Expected both True, got verifier={v4_pass} err={err}"

    # ── Test step 4 noise wrong output ────────────────────────────────────
    step4_noise = s4["noise_wrong_output"]
    v4n, err = s4["session_verifier"](step4_noise)
    o4n = s4["ground_truth_evaluator"](step4_noise)
    print(f"Step4 noise output  → verifier={v4n}, oracle={o4n}  (oracle should be False)")
    assert not o4n, f"Expected oracle=False for step4 noise, got {o4n}"

    # ── Test step 4 (cascade: wrong hce propagates all the way) ───────────
    s4_cascade = _compose_step4([step1_wrong, step2_correct, step3_correct])
    v4c, err = s4_cascade["session_verifier"](step4_correct)
    o4c = s4_cascade["ground_truth_evaluator"](step4_correct)
    print(f"Step4 cascade path  → verifier={v4c}, oracle={o4c}  (should be False)")
    assert not o4c, f"Expected oracle=False when hce is wrong in step4 cascade"

    print("\nAll smoke tests passed.")


if __name__ == "__main__":
    _smoke_test()
