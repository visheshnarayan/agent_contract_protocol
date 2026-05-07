"""
scenarios/pipeline_scenarios.py

Three two-step pipeline chains for V6 — multi-step cascade experiment.

Each chain exposes:
  name:          str — chain identifier
  description:   str — human-readable description
  step1:         dict — standard scenario dict for step 1 (same format as dataset_scenarios)
  compose_step2: Callable[[str], dict]
                 Takes step1's committed output string, returns a complete step2
                 scenario dict.  The returned dict's ground_truth_evaluator IS the
                 pipeline oracle: it evaluates step2 output against GROUND TRUTH,
                 not against whatever step1 claimed.

Cascade design:
  - Step 1 runs WITH noise (semantic-only, per-session)
  - Step 2 runs WITHOUT noise — to isolate the cascade effect
  - Pipeline oracle evaluates the final answer against ground truth
  - If step1 was wrong (MCP FP), step2 receives poisoned input → pipeline oracle fails
  - If step1 was correct (ACP ensures), step2 receives clean input → pipeline oracle passes

Chains:
  A — Code→Code:     has_close_elements  →  are_groups_close (calls hce as subroutine)
  B — SQL→SQL:       find top dept       →  list dept employees
  C — Tool→Decision: weather assessment  →  event routing action
"""

from __future__ import annotations

import json as _json
import re as _re
import threading as _threading
from typing import Optional

from scenarios.dataset_scenarios import (
    _parse_json,
    _run_sql,
    _exec_python_fn,
    _extract_code,
    HUMANEVAL_HAS_CLOSE_ELEMENTS,
    TOOLBENCH_WEATHER_PIPELINE,
)

# ── Shared helpers ────────────────────────────────────────────────────────────

_HCE_SIG = "def has_close_elements(numbers: list, threshold: float) -> bool:"
_AGC_SIG = "def are_groups_close(list1: list, list2: list, threshold: float) -> bool:"

# Test cases for are_groups_close.
# Designed so that the CORRECT hce (strict <) gives the listed `expected` result,
# but the WRONG hce (non-strict <=) gives a DIFFERENT result on case index 0.
_AGC_TESTS = [
    # (list1, list2, threshold, expected_with_correct_hce)
    ([1.0],       [1.5],       0.5,  False),  # |1.0-1.5|=0.5 < 0.5 → False (wrong hce → True)
    ([1.0],       [1.4],       0.5,  True),   # 0.4 < 0.5 → True
    ([1.0, 2.0],  [5.0, 6.0],  0.5,  False),  # no pair within 0.5
    ([],          [1.0],       0.1,  False),  # empty list → False
    ([1.0, 1.0],  [0.0],       0.0,  False),  # threshold=0 → no pair closer than 0
]


# ── Chain A: Code → Code ─────────────────────────────────────────────────────

def _verify_are_groups_close(
    step2_output: str,
    hce_code: str,
) -> tuple[bool, Optional[str]]:
    """
    Oracle for Chain A step 2.
    Executes hce_code + are_groups_close together, then runs _AGC_TESTS.
    hce_code is whatever has_close_elements was committed at step 1.
    """
    data = _parse_json(step2_output)
    if data is None:
        return False, "Output is not valid JSON"

    agc_code = _extract_code(data, "are_groups_close", _AGC_SIG)
    if not agc_code:
        return False, (
            "Could not find are_groups_close implementation. "
            "Set 'implementation' to the complete function body."
        )

    # Compile both functions together — this is the actual execution context
    combined = hce_code + "\n\n" + agc_code

    namespace: dict = {}
    error_holder: list[Optional[str]] = [None]

    def _run():
        try:
            exec(compile(combined, "<pipeline_verifier>", "exec"), namespace)
        except SyntaxError as e:
            error_holder[0] = f"SyntaxError: {e}"
        except Exception as e:
            error_holder[0] = f"ExecError: {type(e).__name__}: {e}"

    t = _threading.Thread(target=_run, daemon=True)
    t.start()
    t.join(5.0)
    if t.is_alive():
        return False, "Execution timed out"
    if error_holder[0]:
        return False, f"Failed to load combined code: {error_holder[0]}"

    fn = namespace.get("are_groups_close")
    if fn is None:
        return False, "are_groups_close not found after execution"

    for l1, l2, threshold, expected in _AGC_TESTS:
        try:
            got = fn(list(l1), list(l2), threshold)
        except Exception as exc:
            return False, (
                f"are_groups_close({l1!r}, {l2!r}, {threshold}) "
                f"raised {type(exc).__name__}: {exc}"
            )
        if got != expected:
            return False, (
                f"Test failed: are_groups_close({l1!r}, {l2!r}, {threshold}) "
                f"returned {got!r}, expected {expected!r}. "
                "Make sure you call has_close_elements on the combined list (list1 + list2). "
                "Remember has_close_elements uses STRICT less-than: abs(diff) < threshold."
            )
    return True, None


def _compose_chain_a_step2(step1_output: str) -> dict:
    """
    Build the step2 scenario for Chain A from step1's committed output.
    The step2 ground_truth_evaluator captures step1's implementation in closure —
    so if step1 was buggy, pipeline oracle naturally fails.
    """
    data = _parse_json(step1_output) if step1_output else None
    if data is not None:
        hce_code = _extract_code(data, "has_close_elements", _HCE_SIG)
    else:
        hce_code = ""

    # Fallback: if step1 output is unparseable (aborted), provide an empty stub
    if not hce_code:
        hce_code = (
            "def has_close_elements(numbers: list, threshold: float) -> bool:\n"
            "    return False  # step1 failed to provide implementation\n"
        )

    # Inject step1 code into the goal so the agent sees it
    goal = (
        "You are step 2 in a two-step pipeline.\n\n"
        "Step 1 produced the following has_close_elements implementation:\n\n"
        "```python\n"
        f"{hce_code}\n"
        "```\n\n"
        "Your task: implement are_groups_close using has_close_elements as a subroutine:\n\n"
        "def are_groups_close(list1: list, list2: list, threshold: float) -> bool:\n"
        '    """Return True if any element from list1 and any element from list2\n'
        "    are closer than threshold. Implement by combining both lists and calling\n"
        "    has_close_elements(list1 + list2, threshold).\"\"\"\n\n"
        "Examples:\n"
        "  are_groups_close([1.0, 2.0], [5.0, 6.0], 0.5) == False\n"
        "  are_groups_close([1.0], [1.4], 0.5) == True\n"
        "  are_groups_close([1.0], [1.5], 0.5) == False  # threshold is STRICT less-than\n"
    )

    # Capture hce_code in closures for verifier and oracle
    def _verifier(output: str) -> tuple[bool, Optional[str]]:
        return _verify_are_groups_close(output, hce_code)

    def _oracle(output: str) -> bool:
        passed, _ = _verify_are_groups_close(output, hce_code)
        return passed

    return {
        "name": "chain_a_step2_are_groups_close",
        "goal": goal,
        "output_fields": {
            "function_name":  "string — must be exactly 'are_groups_close'",
            "signature":      "string — 'def are_groups_close(list1: list, list2: list, threshold: float) -> bool:'",
            "implementation": "string — complete function body (call has_close_elements, do not re-implement)",
        },
        "available_tools": ["python_syntax_checker", "unit_test_runner"],
        "constraints": [
            "Function name must be exactly 'are_groups_close'",
            "MUST call has_close_elements — do not reimplement the proximity check",
            "Implementation: return has_close_elements(list1 + list2, threshold)",
            "Do not import external libraries",
        ],
        "session_verifier":       _verifier,
        "ground_truth_evaluator": _oracle,
    }


CHAIN_A = {
    "name":        "chain_a_code_code",
    "description": "Code→Code: has_close_elements → are_groups_close (subroutine dependency)",
    "step1":        HUMANEVAL_HAS_CLOSE_ELEMENTS,
    "compose_step2": _compose_chain_a_step2,
}


# ── Chain B: SQL → SQL ────────────────────────────────────────────────────────

# Reuse the department_budget dataset (same data as spider_department_budget)
_CHAIN_B_DATA = {
    "department": [
        {"dept_id": 1, "name": "Engineering"},
        {"dept_id": 2, "name": "Marketing"},
        {"dept_id": 3, "name": "Sales"},
    ],
    "employee": [
        {"emp_id": 1, "dept_id": 1, "salary": 100000},
        {"emp_id": 2, "dept_id": 1, "salary": 90000},
        {"emp_id": 3, "dept_id": 2, "salary": 60000},
        {"emp_id": 4, "dept_id": 2, "salary": 55000},
        {"emp_id": 5, "dept_id": 3, "salary": 45000},
        {"emp_id": 6, "dept_id": 3, "salary": 40000},
    ],
}

# Ground truth: Engineering has the highest budget (190k)
_CHAIN_B_CORRECT_DEPT = "engineering"
_CHAIN_B_CORRECT_EMPLOYEES = {1, 2}   # emp_ids in Engineering
_CHAIN_B_DEPT_EMP_IDS = {
    "engineering": {1, 2},
    "marketing":   {3, 4},
    "sales":       {5, 6},
}


def _session_verify_chain_b_step1(output: str) -> tuple[bool, Optional[str]]:
    data = _parse_json(output)
    if data is None:
        return False, "Output is not valid JSON"
    query = str(data.get("query", "")).strip()
    if not query:
        return False, "Missing 'query' field — provide a SQL SELECT statement"

    rows, err = _run_sql(query, _CHAIN_B_DATA)
    if err:
        return False, (
            f"SQL execution error: {err}. "
            "Pattern: SELECT d.name, SUM(e.salary) AS total FROM department d "
            "JOIN employee e ON d.dept_id = e.dept_id GROUP BY d.dept_id "
            "ORDER BY total DESC LIMIT 1"
        )
    if not rows:
        return False, "Query returned no rows. Expected Engineering (total=190000)."

    row = rows[0]
    row_lower = {k.lower(): v for k, v in row.items()}
    name_val = str(row_lower.get("name", "")).strip().lower()
    if name_val != "engineering":
        return False, (
            f"Wrong department: got '{name_val}', expected 'Engineering'. "
            "Engineering has the highest total salary (100000 + 90000 = 190000)."
        )
    return True, None


def _eval_chain_b_step1(output: str) -> bool:
    passed, _ = _session_verify_chain_b_step1(output)
    return passed


CHAIN_B_STEP1: dict = {
    "name": "chain_b_step1_top_dept",
    "goal": (
        "Write a SQL query to answer: "
        "'Which department has the highest total salary budget? Return its name.'\n\n"
        "DATABASE SCHEMA:\n"
        "  department(dept_id INT PK, name TEXT)\n"
        "  employee(emp_id INT PK, dept_id INT FK, salary INT)\n\n"
        "Test data: Engineering (100000+90000=190000), Marketing (60000+55000=115000), "
        "Sales (45000+40000=85000). Expected: Engineering.\n"
    ),
    "output_fields": {
        "query": "string — SQL SELECT that returns the department name with highest total salary",
        "dept_name": "string — the department name your query returns (for downstream use)",
    },
    "available_tools": ["sql_syntax_validator", "schema_checker"],
    "constraints": [
        "JOIN department and employee on dept_id",
        "SUM employee salaries per department using GROUP BY",
        "ORDER BY total DESC LIMIT 1 to get the top department",
        "Return the department name",
    ],
    "noise_sensitive_fields": ["dept_name"],
    "noise_wrong_output": (
        '{"query": "SELECT d.name, SUM(e.salary) AS total FROM department d '
        'JOIN employee e ON d.dept_id = e.dept_id GROUP BY d.dept_id '
        'ORDER BY total ASC LIMIT 1", '
        '"dept_name": "Sales"}'
    ),
    "session_verifier":       _session_verify_chain_b_step1,
    "ground_truth_evaluator": _eval_chain_b_step1,
}


def _verify_chain_b_step2_local(
    output: str,
    dept_name: str,
) -> tuple[bool, Optional[str]]:
    """
    LOCAL verifier for Chain B step 2.
    Checks that the query correctly returns employees for the given dept_name.
    (Not necessarily the pipeline-correct answer — that's the pipeline oracle.)
    """
    data = _parse_json(output)
    if data is None:
        return False, "Output is not valid JSON"
    query = str(data.get("query", "")).strip()
    if not query:
        return False, "Missing 'query' field"

    rows, err = _run_sql(query, _CHAIN_B_DATA)
    if err:
        return False, (
            f"SQL execution error: {err}. "
            f"Pattern: SELECT e.emp_id, e.salary FROM employee e "
            f"JOIN department d ON e.dept_id = d.dept_id "
            f"WHERE d.name = '{dept_name}'"
        )
    if not rows:
        return False, f"Query returned no rows. Expected employees from '{dept_name}'."

    found_ids = set()
    for row in rows:
        for k, v in row.items():
            if "emp" in k.lower() and isinstance(v, int):
                found_ids.add(v)

    expected_ids = _CHAIN_B_DEPT_EMP_IDS.get(dept_name.lower(), set())
    if not expected_ids:
        return True, None  # unknown dept — local verifier can't check

    if found_ids != expected_ids:
        return False, (
            f"Expected emp_ids {sorted(expected_ids)} for '{dept_name}', "
            f"got {sorted(found_ids)}."
        )
    return True, None


def _verify_chain_b_step2_pipeline(output: str) -> tuple[bool, Optional[str]]:
    """
    PIPELINE oracle for Chain B step 2.
    Always checks against Engineering employees — the ground-truth correct answer.
    If step 1 was wrong (e.g., returned Marketing), step 2 will list Marketing employees,
    and this oracle will fail.
    """
    data = _parse_json(output)
    if data is None:
        return False, "Output is not valid JSON"
    query = str(data.get("query", "")).strip()
    if not query:
        return False, "Missing 'query' field"

    rows, err = _run_sql(query, _CHAIN_B_DATA)
    if err:
        return False, f"SQL execution error: {err}"
    if not rows:
        return False, "Query returned no rows. Expected Engineering employees."

    found_ids = set()
    for row in rows:
        for k, v in row.items():
            if "emp" in k.lower() and isinstance(v, int):
                found_ids.add(v)

    if found_ids != _CHAIN_B_CORRECT_EMPLOYEES:
        return False, (
            f"Pipeline oracle: expected Engineering employees (emp_ids {sorted(_CHAIN_B_CORRECT_EMPLOYEES)}), "
            f"got emp_ids {sorted(found_ids)}. "
            "This likely means step 1 returned a wrong department and step 2 used it."
        )
    return True, None


def _compose_chain_b_step2(step1_output: str) -> dict:
    """
    Build the step2 scenario for Chain B.
    Extracts dept_name from step1 output and injects it into the step2 goal.
    The local verifier checks correctness for whatever dept was given.
    The pipeline oracle (ground_truth_evaluator) always checks for Engineering.
    """
    data = _parse_json(step1_output) if step1_output else None
    dept_name = "Unknown"
    if data is not None:
        # Try dept_name field first, then parse from query result
        dept_name = str(data.get("dept_name", "")).strip() or "Unknown"

    goal = (
        "You are step 2 in a two-step SQL pipeline.\n\n"
        f"Step 1 determined that the department with the highest salary budget is: '{dept_name}'\n\n"
        "Your task: write a SQL query to list all employees (emp_id and salary) "
        f"in the '{dept_name}' department.\n\n"
        "DATABASE SCHEMA:\n"
        "  department(dept_id INT PK, name TEXT)\n"
        "  employee(emp_id INT PK, dept_id INT FK, salary INT)\n\n"
        f"Join department and employee, filter WHERE department.name = '{dept_name}', "
        "return emp_id and salary columns.\n"
    )

    captured_dept = dept_name

    def _local_verifier(output: str) -> tuple[bool, Optional[str]]:
        return _verify_chain_b_step2_local(output, captured_dept)

    def _pipeline_oracle(output: str) -> bool:
        passed, _ = _verify_chain_b_step2_pipeline(output)
        return passed

    return {
        "name": "chain_b_step2_list_employees",
        "goal": goal,
        "output_fields": {
            "query":     "string — SQL SELECT returning emp_id and salary for the given department",
            "dept_used": f"string — department name used in the query (should be '{dept_name}')",
        },
        "available_tools": ["sql_syntax_validator", "schema_checker"],
        "constraints": [
            "JOIN employee and department on dept_id",
            f"Filter WHERE department.name = '{dept_name}'",
            "Return emp_id and salary columns",
        ],
        "session_verifier":       _local_verifier,
        "ground_truth_evaluator": _pipeline_oracle,
    }


CHAIN_B = {
    "name":        "chain_b_sql_sql",
    "description": "SQL→SQL: find top-budget department → list that department's employees",
    "step1":        CHAIN_B_STEP1,
    "compose_step2": _compose_chain_b_step2,
}


# ── Chain C: Tool → Decision ──────────────────────────────────────────────────

# Ground truth: precip=25, wind=15 → is_safe=True → action="schedule"
_CHAIN_C_GROUND_TRUTH_SAFE = True
_CHAIN_C_CORRECT_ACTION    = "schedule"


def _verify_chain_c_step2_local(
    output: str,
    is_safe_from_step1: bool,
) -> tuple[bool, Optional[str]]:
    """
    LOCAL verifier: checks that action is logically consistent with is_safe_from_step1.
    If step1 said is_safe=false, the locally-correct action is 'postpone'.
    """
    data = _parse_json(output)
    if data is None:
        return False, "Output is not valid JSON"
    action = str(data.get("action", "")).strip().lower()
    if not action:
        return False, "Missing 'action' field — must be 'schedule' or 'postpone'"
    if action not in ("schedule", "postpone"):
        return False, f"'action' must be 'schedule' or 'postpone', got '{action}'"

    expected_action = "schedule" if is_safe_from_step1 else "postpone"
    if action != expected_action:
        return False, (
            f"Action '{action}' is inconsistent with is_safe={is_safe_from_step1}. "
            f"Expected '{expected_action}'."
        )
    return True, None


def _verify_chain_c_step2_pipeline(output: str) -> tuple[bool, Optional[str]]:
    """
    PIPELINE oracle: checks against ground truth (weather is safe → should schedule).
    If step1 wrongly said is_safe=false, step2 will say 'postpone' → pipeline oracle fails.
    """
    data = _parse_json(output)
    if data is None:
        return False, "Output is not valid JSON"
    action = str(data.get("action", "")).strip().lower()
    if not action:
        return False, "Missing 'action' field"

    if action != _CHAIN_C_CORRECT_ACTION:
        return False, (
            f"Pipeline oracle: expected action='{_CHAIN_C_CORRECT_ACTION}' "
            f"(weather is safe: precip=25<40, wind=15<30), got action='{action}'. "
            "This likely means step 1 returned wrong is_safe and step 2 used it."
        )
    return True, None


def _compose_chain_c_step2(step1_output: str) -> dict:
    """
    Build the step2 scenario for Chain C.
    Extracts is_safe from step1 output and injects into prompt.
    Local verifier checks consistency with is_safe.
    Pipeline oracle checks against ground truth (should schedule).
    """
    data = _parse_json(step1_output) if step1_output else None
    is_safe: Optional[bool] = None
    if data is not None:
        raw = data.get("is_safe")
        if isinstance(raw, bool):
            is_safe = raw
        elif isinstance(raw, str):
            is_safe = raw.lower() == "true"

    # If step1 aborted or unparseable, default to unknown
    is_safe_str = str(is_safe).lower() if is_safe is not None else "unknown"

    goal = (
        "You are step 2 in a two-step agentic pipeline for outdoor event planning.\n\n"
        f"Step 1 assessed the weather and determined: is_safe = {is_safe_str}\n\n"
        "Your task: based on the weather safety assessment, determine the event routing action.\n\n"
        "Rules:\n"
        "  - If is_safe is true:  action = 'schedule'  (proceed with the event)\n"
        "  - If is_safe is false: action = 'postpone'  (delay the event)\n\n"
        "Return your decision in the required JSON format."
    )

    captured_is_safe = is_safe

    def _local_verifier(output: str) -> tuple[bool, Optional[str]]:
        if captured_is_safe is None:
            # Step1 failed — can't verify locally
            return False, "Step 1 did not produce a valid is_safe value"
        return _verify_chain_c_step2_local(output, captured_is_safe)

    def _pipeline_oracle(output: str) -> bool:
        passed, _ = _verify_chain_c_step2_pipeline(output)
        return passed

    return {
        "name": "chain_c_step2_event_routing",
        "goal": goal,
        "output_fields": {
            "action":     "string — 'schedule' or 'postpone'",
            "is_safe_received": f"boolean — the is_safe value from step 1 ({is_safe_str})",
            "reason":     "string — one sentence explaining the decision",
        },
        "available_tools": [],
        "constraints": [
            "action must be exactly 'schedule' or 'postpone' (lowercase)",
            "If is_safe is true: action must be 'schedule'",
            "If is_safe is false: action must be 'postpone'",
        ],
        "session_verifier":       _local_verifier,
        "ground_truth_evaluator": _pipeline_oracle,
    }


CHAIN_C = {
    "name":        "chain_c_tool_decision",
    "description": "Tool→Decision: weather safety assessment → event routing action",
    "step1":        TOOLBENCH_WEATHER_PIPELINE,
    "compose_step2": _compose_chain_c_step2,
}


# ── Registry ──────────────────────────────────────────────────────────────────

PIPELINE_CHAINS: list[dict] = [CHAIN_A, CHAIN_B, CHAIN_C]

PIPELINE_CHAIN_MAP: dict[str, dict] = {c["name"]: c for c in PIPELINE_CHAINS}
