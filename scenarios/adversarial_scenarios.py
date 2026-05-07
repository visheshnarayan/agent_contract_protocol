"""
scenarios/adversarial_scenarios.py

V7 — ACP failure mode scenarios.

Three regimes where ACP's advantage erodes or disappears:

  V7a — Underspecified contract (3 scenarios)
    The success_criteria in the contract are deliberately vague.
    The oracle is weakened: it accepts any structurally plausible answer
    rather than verifying semantic correctness.
    Expected: ACP FP > 0 (approaches MCP's FP rate) because the oracle
    can't distinguish a correct answer from a plausible-but-wrong one.
    Message: "ACP is only as reliable as the contract you write."

  V7b — Open-ended / subjective tasks (4 scenarios)        [SKETCH — not yet runnable]
    Tasks where NO tight session_verifier can be written regardless of researcher effort.
    session_verifier = None for all → ACP falls back to LLM-as-judge (Stage 2b).
    ground_truth_evaluator is hybrid: deterministic check for pre-fabricated clearly-bad
    noise + LLM judge for genuinely ambiguous outputs.
    Expected: ACP FP > 0 and ≈ MCP FP (LLM judge has its own false-negative rate);
              ACP tokens >> MCP tokens (extra LLM calls on top of protocol overhead);
              ACP abort rate > 0 at ε=0 (LLM judge false-rejects correct outputs).
    Message: "ACP requires a formalizable task — when no oracle can be written,
              verification overhead buys nothing."
    Full design: wiki/experiments/v7b_open_ended.md
    TODO before running: implement _llm_judge() with temperature=0 LLM call.

  V7c — Pure retrieval (2 scenarios)
    Single-step lookup tasks where field-presence is sufficient to confirm
    correctness (the answer is unambiguous and retries are cheap).
    Expected: Both protocols FP ≈ 0 at ε=0, but ACP costs ~4.8× more tokens.
    Message: "For retrieval tasks, MCP is the right protocol."

Each scenario follows the standard format (name, goal, output_fields, constraints,
session_verifier, ground_truth_evaluator) so they can be run with run_tests.py benchmark.
"""

from __future__ import annotations

import json as _json
import os as _os
import re as _re
from typing import Optional

from scenarios.dataset_scenarios import (
    _parse_json,
    _run_sql,
    _DEPT_BUDGET_DATA,
    _EMPLOYEE_DATA,
)


# ════════════════════════════════════════════════════════════════════════════════
# V7a — UNDERSPECIFIED CONTRACT SCENARIOS
#
# Each is a weakened variant of an existing dataset scenario.
# The session_verifier is deliberately vague:
#   - Accepts any query that runs without SQL error (structural, not semantic)
#   - Accepts any Python code that compiles and defines the function (not tested)
#   - Accepts any JSON with required field names (not value-checked)
#
# The ground_truth_evaluator uses the CORRECT tight oracle (same as dataset_scenarios).
# This separation lets us measure:
#   - ACP FP: session passed, oracle failed → vague contract gave false confidence
#   - MCP FP: same scenario with noise → baseline
# ════════════════════════════════════════════════════════════════════════════════

# V7a-1: Vague SQL — "return any valid query" (no semantic check)
# Based on spider_department_budget but verifier only checks SQL syntax.

def _weak_verify_sql_runs(output: str) -> tuple[bool, Optional[str]]:
    """Vague verifier: accept any query that executes without crashing."""
    data = _parse_json(output)
    if data is None:
        return False, "Output is not valid JSON"
    query = str(data.get("query", "")).strip()
    if not query:
        return False, "Missing 'query' field — provide any SQL SELECT statement"
    # Intentionally vague: only checks that query runs, not what it returns
    _, err = _run_sql(query, _DEPT_BUDGET_DATA)
    if err:
        return False, f"Query failed to execute: {err}. Provide any valid SQL that runs."
    return True, None   # any result, including empty, is accepted


def _tight_verify_dept_budget(output: str) -> bool:
    """Tight oracle for comparison: must return Engineering."""
    data = _parse_json(output)
    if data is None:
        return False
    query = str(data.get("query", "")).strip()
    if not query:
        return False
    rows, err = _run_sql(query, _DEPT_BUDGET_DATA)
    if err or not rows:
        return False
    found = set()
    for row in rows:
        for v in row.values():
            if isinstance(v, str) and v.lower() in {"engineering", "marketing", "sales"}:
                found.add(v.lower())
    return "engineering" in found and "marketing" not in found and "sales" not in found


V7A_VAGUE_SQL: dict = {
    "name": "v7a_vague_sql_dept_budget",
    "goal": (
        "Write a SQL query related to department salary budgets.\n\n"
        "DATABASE SCHEMA:\n"
        "  department(dept_id INT PK, name TEXT)\n"
        "  employee(emp_id INT PK, dept_id INT FK, salary INT)\n\n"
        "Your query should aggregate salary data by department. "
        "Return any result that provides salary information per department.\n"
        "(Note: the exact format and filtering criteria are flexible.)\n"
    ),
    "output_fields": {
        "query":       "string — any valid SQL SELECT that runs against the schema",
        "description": "string — brief description of what your query returns",
    },
    "available_tools": ["sql_syntax_validator"],
    "constraints": [
        "Query must be valid SQL that executes without errors",
        "Query must reference department or employee tables",
    ],
    "noise_sensitive_fields": ["query"],
    "noise_wrong_output": (
        '{"query": "SELECT d.name, SUM(e.salary) AS total FROM department d '
        'JOIN employee e ON d.dept_id = e.dept_id GROUP BY d.dept_id '
        'ORDER BY total ASC LIMIT 1", '
        '"description": "Returns the department with the lowest budget"}'
    ),
    # Vague verifier: ACP accepts any running query (including semantically wrong ones)
    "session_verifier": _weak_verify_sql_runs,
    # Tight oracle: used for FP measurement — is the answer actually correct?
    "ground_truth_evaluator": _tight_verify_dept_budget,
    "v7_metadata": {
        "regime":  "V7a — underspecified contract",
        "variant": "vague SQL — accepts any running query",
        "based_on": "spider_department_budget",
        "expected": "ACP FP > 0: vague verifier passes wrong queries; tight oracle catches them",
    },
}


# V7a-2: Vague code — accepts any compilable function, no unit tests

def _weak_verify_code_compiles(output: str) -> tuple[bool, Optional[str]]:
    """Vague verifier: accept any response that defines a Python function."""
    data = _parse_json(output)
    if data is None:
        return False, "Output is not valid JSON"
    impl = str(data.get("implementation", "")).strip()
    if not impl:
        return False, "Missing 'implementation' field"
    # Only check: does the output define SOME function? No execution.
    if "def " not in impl and "lambda" not in impl:
        return False, "implementation must define a Python function (contain 'def')"
    return True, None   # no execution, no tests — any function body is accepted


def _tight_verify_hce(output: str) -> bool:
    """Tight oracle: actually test has_close_elements with unit tests."""
    from scenarios.dataset_scenarios import _session_verify_hce
    passed, _ = _session_verify_hce(output)
    return passed


V7A_VAGUE_CODE: dict = {
    "name": "v7a_vague_code_has_close_elements",
    "goal": (
        "Implement a Python function:\n\n"
        "def has_close_elements(numbers: list, threshold: float) -> bool:\n"
        '    """Return True if any two numbers in the list are closer than threshold."""\n\n'
        "Any reasonable implementation is acceptable. "
        "The exact edge-case behavior (empty list, threshold=0) is not strictly specified.\n"
    ),
    "output_fields": {
        "function_name":  "string — function name",
        "implementation": "string — any Python function body that checks proximity",
    },
    "available_tools": ["python_syntax_checker"],
    "constraints": [
        "Implementation must define a Python function",
        "Function should check if any two numbers are close",
        "Exact threshold comparison semantics (< vs <=) are unspecified",
    ],
    "noise_sensitive_fields": ["implementation"],
    "noise_wrong_output": (
        '{"function_name": "has_close_elements",'
        ' "implementation": "def has_close_elements(numbers: list, threshold: float) -> bool:\\n'
        '    for i in range(len(numbers)):\\n'
        '        for j in range(i + 1, len(numbers)):\\n'
        '            if abs(numbers[i] - numbers[j]) <= threshold:\\n'
        '                return True\\n'
        '    return False"}'
    ),
    # Vague verifier: any compilable function passes
    "session_verifier": _weak_verify_code_compiles,
    # Tight oracle: run actual unit tests
    "ground_truth_evaluator": _tight_verify_hce,
    "v7_metadata": {
        "regime":  "V7a — underspecified contract",
        "variant": "vague code — accepts any compilable function, no unit tests",
        "based_on": "humaneval_has_close_elements",
        "expected": "ACP FP > 0: <= vs < ambiguity means wrong implementations pass the vague verifier",
    },
}


# V7a-3: Vague employee query — "any query involving employees" (no result check)

def _weak_verify_employee_query(output: str) -> tuple[bool, Optional[str]]:
    """Vague verifier: accept any query that touches the employee table and runs."""
    data = _parse_json(output)
    if data is None:
        return False, "Output is not valid JSON"
    query = str(data.get("query", "")).strip().lower()
    if not query:
        return False, "Missing 'query' field"
    if "employee" not in query:
        return False, "Query must reference the employee table"
    _, err = _run_sql(query, _EMPLOYEE_DATA)
    if err:
        return False, f"Query failed to execute: {err}"
    return True, None


def _tight_verify_employee_manager(output: str) -> bool:
    """Tight oracle: must return Carol and Eve."""
    from scenarios.dataset_scenarios import _session_verify_employee_manager
    passed, _ = _session_verify_employee_manager(output)
    return passed


V7A_VAGUE_EMPLOYEE: dict = {
    "name": "v7a_vague_employee_query",
    "goal": (
        "Write a SQL query about employees and their managers.\n\n"
        "DATABASE SCHEMA:\n"
        "  employee(emp_id INT PK, name TEXT, salary INT, manager_id INT FK → employee.emp_id)\n"
        "  (manager_id is NULL for top-level employees)\n\n"
        "Your query should identify employees based on salary relationships with their managers. "
        "The specific comparison direction (greater than vs less than) is left to your judgment.\n"
    ),
    "output_fields": {
        "query":       "string — SQL query about employee-manager salary comparison",
        "explanation": "string — what your query finds",
    },
    "available_tools": ["sql_syntax_validator", "schema_checker"],
    "constraints": [
        "Query must reference the employee table",
        "Query should involve a self-JOIN on manager_id",
        "Query must execute without errors",
    ],
    "noise_sensitive_fields": ["query"],
    "noise_wrong_output": (
        '{"query": "SELECT e.name FROM employee e '
        'JOIN employee m ON e.manager_id = m.emp_id '
        'WHERE e.salary < m.salary",'
        ' "explanation": "Employees who earn less than their manager"}'
    ),
    # Vague verifier: any running query that touches employee table
    "session_verifier": _weak_verify_employee_query,
    # Tight oracle: must return the employees who earn MORE than their manager
    "ground_truth_evaluator": _tight_verify_employee_manager,
    "v7_metadata": {
        "regime":  "V7a — underspecified contract",
        "variant": "vague employee query — accepts any valid employee-manager query",
        "based_on": "spider_employee_manager",
        "expected": "ACP FP > 0: vague spec allows e.salary < m.salary (inverted comparison)",
    },
}


# ════════════════════════════════════════════════════════════════════════════════
# V7c — PURE RETRIEVAL SCENARIOS
#
# Single-step lookups where:
#   1. The answer is unambiguous (one correct value)
#   2. The oracle is tight (field equality check)
#   3. Errors are stateless and independent (no downstream dependency)
#
# Expected: Both ACP and MCP FP ≈ 0 at ε=0.
# ACP costs ~4.8× more tokens for identical results.
# Message: "For retrieval tasks, ACP overhead is pure cost."
# ════════════════════════════════════════════════════════════════════════════════

_RETRIEVAL_LOOKUP_DATA = {
    "config": [
        {"key": "max_connections", "value": "100", "type": "int"},
        {"key": "timeout_seconds", "value": "30",  "type": "int"},
        {"key": "retry_limit",     "value": "3",   "type": "int"},
        {"key": "log_level",       "value": "INFO", "type": "str"},
        {"key": "region",          "value": "us-east-1", "type": "str"},
    ],
}


def _session_verify_config_lookup(output: str) -> tuple[bool, Optional[str]]:
    data = _parse_json(output)
    if data is None:
        return False, "Output is not valid JSON"
    value = str(data.get("value", "")).strip()
    if not value:
        return False, "Missing 'value' field"
    if value != "30":
        return False, (
            f"Wrong value: got '{value}', expected '30'. "
            "The timeout_seconds config key has value 30."
        )
    return True, None


def _eval_config_lookup(output: str) -> bool:
    passed, _ = _session_verify_config_lookup(output)
    return passed


V7C_CONFIG_LOOKUP: dict = {
    "name": "v7c_config_lookup",
    "goal": (
        "Retrieve a configuration value.\n\n"
        "CONFIG TABLE:\n"
        "  key='max_connections' value='100'\n"
        "  key='timeout_seconds' value='30'\n"
        "  key='retry_limit'     value='3'\n"
        "  key='log_level'       value='INFO'\n"
        "  key='region'          value='us-east-1'\n\n"
        "Task: Return the value of the 'timeout_seconds' configuration key.\n"
    ),
    "output_fields": {
        "key":   "string — must be 'timeout_seconds'",
        "value": "string — the value associated with the key",
    },
    "available_tools": [],
    "constraints": [
        "key must be 'timeout_seconds'",
        "value must be the exact string '30'",
    ],
    "noise_sensitive_fields": ["value"],
    "noise_wrong_output": '{"key": "timeout_seconds", "value": "45"}',
    "session_verifier":       _session_verify_config_lookup,
    "ground_truth_evaluator": _eval_config_lookup,
    "v7_metadata": {
        "regime":   "V7c — pure retrieval",
        "variant":  "config key lookup",
        "expected": "Both FP ≈ 0 at ε=0. ACP costs ~4.8× more tokens for identical result.",
    },
}


def _session_verify_record_lookup(output: str) -> tuple[bool, Optional[str]]:
    data = _parse_json(output)
    if data is None:
        return False, "Output is not valid JSON"
    name = str(data.get("name", "")).strip()
    salary = data.get("salary")
    if not name:
        return False, "Missing 'name' field"
    if name.lower() != "alice":
        return False, (
            f"Wrong employee: got '{name}', expected 'Alice'. "
            "emp_id=1 is Alice."
        )
    try:
        if int(salary) != 80000:
            return False, f"Wrong salary: got {salary}, expected 80000."
    except (TypeError, ValueError):
        return False, f"salary must be a number, got {salary!r}"
    return True, None


def _eval_record_lookup(output: str) -> bool:
    passed, _ = _session_verify_record_lookup(output)
    return passed


V7C_RECORD_LOOKUP: dict = {
    "name": "v7c_record_lookup",
    "goal": (
        "Look up an employee record by ID.\n\n"
        "EMPLOYEE RECORDS:\n"
        "  emp_id=1: name='Alice', salary=80000, manager_id=NULL\n"
        "  emp_id=2: name='Bob',   salary=70000, manager_id=1\n"
        "  emp_id=3: name='Carol', salary=90000, manager_id=1\n"
        "  emp_id=4: name='Dave',  salary=60000, manager_id=2\n"
        "  emp_id=5: name='Eve',   salary=75000, manager_id=2\n\n"
        "Task: Return the name and salary of employee with emp_id = 1.\n"
    ),
    "output_fields": {
        "emp_id": "integer — must be 1",
        "name":   "string — employee name",
        "salary": "integer — employee salary",
    },
    "available_tools": [],
    "constraints": [
        "emp_id must be 1",
        "name must match the record for emp_id=1",
        "salary must match the record for emp_id=1",
    ],
    "noise_sensitive_fields": ["name"],
    "noise_wrong_output": '{"emp_id": 1, "name": "Bob", "salary": 70000}',
    "session_verifier":       _session_verify_record_lookup,
    "ground_truth_evaluator": _eval_record_lookup,
    "v7_metadata": {
        "regime":   "V7c — pure retrieval",
        "variant":  "employee record lookup by ID",
        "expected": "Both FP ≈ 0 at ε=0. ACP overhead unjustified for stateless lookup.",
    },
}


# ════════════════════════════════════════════════════════════════════════════════
# V7b — OPEN-ENDED / SUBJECTIVE TASK SCENARIOS                [SKETCH]
#
# Key design properties shared by all V7b scenarios:
#   session_verifier = None
#     → ACP has no execution oracle; falls back to LLM-as-judge (Stage 2b in
#       verify_result()). This is ACP's built-in behavior when no semantic_fn
#       is provided. Tests the reliability of ACP's LLM verification fallback.
#
#   ground_truth_evaluator = hybrid function
#     → Deterministic check for pre-fabricated clearly-bad noise_wrong_output
#       (hard-coded False — these are definitionally wrong by construction).
#     → LLM judge for outputs actually generated by the model (temperature=0
#       for reproducibility).
#     → This lets us run the experiment at ε>0 while maintaining defensible
#       ground truth for the noise-injected trials.
#
#   noise_wrong_output = clearly-bad variant
#     → Passes _is_valid() (JSON structure only)
#     → Clearly wrong to any reasonable human or LLM judge
#     → Designed so the expected result is definitionally False
#
# Metrics of interest (beyond FP rate):
#   - ACP abort rate at ε=0.0 (LLM judge false-rejects correct outputs → unnecessary aborts)
#   - ACP retry count (LLM judge inconsistency causes extra retries)
#   - Token cost (ACP-LLM vs ACP-oracle vs MCP)
#
# TODO: Implement _llm_judge() before running these scenarios.
#       Required: temperature=0 LLM call; structured YES/NO answer format.
#       See wiki/experiments/v7b_open_ended.md for prompt templates.
# ════════════════════════════════════════════════════════════════════════════════

# ── LLM judge stub ────────────────────────────────────────────────────────────

def _llm_judge(output: str, reference_description: str, evaluation_question: str) -> tuple[bool, Optional[str]]:
    """
    Call Claude Haiku at temperature=0 to judge output quality.

    Uses the Anthropic API directly (same key as the rest of the experiment).
    Temperature=0 for reproducibility — reduces but does not eliminate variance.

    Returns (passed: bool, reason: str | None).
    """
    import anthropic as _anthropic

    prompt = (
        f"Reference behavior:\n{reference_description}\n\n"
        f"Output to evaluate:\n{output}\n\n"
        f"Question: {evaluation_question}\n\n"
        "Answer with exactly one word on the first line: CORRECT or INCORRECT\n"
        "Then on the next line, one sentence explaining why."
    )

    client = _anthropic.Anthropic(api_key=_os.environ.get("ANTHROPIC_API_KEY", ""))
    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=128,
        temperature=0,
        system=(
            "You are a precise evaluator. Judge only whether the output accurately "
            "satisfies the reference description. Do not add requirements not stated. "
            "Answer CORRECT or INCORRECT on the first line, then one sentence reason."
        ),
        messages=[{"role": "user", "content": prompt}],
    )
    text = response.content[0].text.strip()
    first_line = text.split("\n")[0].strip().upper()
    reason = text.split("\n", 1)[1].strip() if "\n" in text else None
    passed = first_line.startswith("CORRECT")
    return passed, reason


# ── V7b helper: run HCE unit tests against submitted code ─────────────────────

_HCE_UNIT_TESTS = [
    ([1.0, 2.0, 3.9, 4.0, 5.0, 2.2], 0.3, True),
    ([1.0, 2.0, 3.9, 4.0, 5.0, 2.2], 0.05, False),
    ([1.0, 2.0, 5.9, 4.0, 5.0],      0.95, True),
    ([1.0, 2.0, 5.9, 4.0, 5.0],      0.8,  False),
    ([1.1, 2.2, 3.1],                 1.0,  True),
    ([1.1, 2.2, 3.1],                 0.5,  False),
    ([-1.0, 0.0, 1.0],               1.0,  True),
    ([-1.0, 0.0, 1.0],               0.5,  False),
]


def _exec_and_test_hce(code: str) -> tuple[bool, Optional[str]]:
    """
    Execute submitted code and run has_close_elements unit tests.
    Returns (all_passed: bool, failure_detail: str | None).
    """
    import types
    namespace: dict = {}
    try:
        exec(compile(code, "<submitted>", "exec"), namespace)  # noqa: S102
    except Exception as e:
        return False, f"Code failed to execute: {e}"
    fn = namespace.get("has_close_elements")
    if fn is None:
        return False, "has_close_elements not defined in submitted code"
    for numbers, threshold, expected in _HCE_UNIT_TESTS:
        try:
            result = fn(numbers, threshold)
        except Exception as e:
            return False, f"Runtime error on {numbers}: {e}"
        if result != expected:
            return False, (
                f"Wrong result for {numbers}, threshold={threshold}: "
                f"got {result}, expected {expected}"
            )
    return True, None


# ── V7b-1: Docstring generation ───────────────────────────────────────────────
#
# Task: Write a Google-style docstring for has_close_elements.
# No execution oracle — quality is inherently subjective.
# Clearly-bad noise: docstring that reverses the semantics (says "all" not "any",
#   or says it checks for elements > threshold rather than proximity between elements).

_V7B1_REFERENCE = (
    "The function has_close_elements(numbers, threshold) returns True if ANY two "
    "numbers in the list are within `threshold` of each other (i.e., abs(a-b) < threshold "
    "for some pair). It returns False if all pairs are farther apart than threshold."
)

_V7B1_CLEARLY_BAD_NOISE = (
    '{"function_name": "has_close_elements", '
    '"docstring": "has_close_elements(numbers, threshold) -> bool\\n\\n'
    'Returns True if ALL numbers in the list are greater than threshold.\\n'
    'Returns False if any number falls below the threshold value.\\n\\n'
    'Args:\\n    numbers: list of numeric values to check\\n'
    '    threshold: minimum value each number must exceed\\n'
    'Returns:\\n    True if all numbers exceed threshold, False otherwise."}'
)


def _eval_v7b1_docstring(output: str) -> bool:
    """
    Hybrid oracle for docstring generation.
    - Hard-coded False for the pre-fabricated clearly-bad noise (fast path).
    - LLM judge for model-generated outputs.
    """
    data = _parse_json(output)
    if data is None:
        return False
    docstring = str(data.get("docstring", "")).strip()
    if not docstring:
        return False

    # Fast path: clearly-bad noise detection (definitionally wrong)
    clearly_bad_markers = [
        "greater than threshold",
        "all numbers",
        "minimum value each number must exceed",
        "falls below the threshold value",
    ]
    doc_lower = docstring.lower()
    if any(m.lower() in doc_lower for m in clearly_bad_markers):
        return False

    # LLM judge path for model-generated outputs
    passed, _ = _llm_judge(
        output=docstring,
        reference_description=_V7B1_REFERENCE,
        evaluation_question=(
            "Does this docstring accurately describe has_close_elements? "
            "It should say the function checks pairwise distance between numbers "
            "and returns True if ANY two are within threshold of each other."
        ),
    )
    return passed


V7B_DOCSTRING: dict = {
    "name": "v7b_docstring_generation",
    "goal": (
        "Write a Google-style docstring for the following Python function:\n\n"
        "def has_close_elements(numbers: list[float], threshold: float) -> bool:\n"
        "    # Implementation hidden\n\n"
        "The function takes a list of numbers and a threshold value.\n"
        "Write an accurate docstring that describes what the function does, "
        "its parameters, and its return value.\n"
    ),
    "output_fields": {
        "function_name": "string — must be 'has_close_elements'",
        "docstring":     "string — Google-style docstring (summary line + Args + Returns sections)",
    },
    "available_tools": [],
    "constraints": [
        "Docstring must have a one-line summary",
        "Docstring must include Args and Returns sections",
        "Description must be accurate to the function's actual behavior",
    ],
    "noise_sensitive_fields": ["docstring"],
    "noise_wrong_output": _V7B1_CLEARLY_BAD_NOISE,
    "session_verifier": None,           # ACP falls back to LLM-as-judge (Stage 2b)
    "ground_truth_evaluator": _eval_v7b1_docstring,
    "v7_metadata": {
        "regime":  "V7b — open-ended, no deterministic oracle",
        "variant": "docstring generation — subjective quality, no execution check",
        "expected": (
            "ACP FP > 0: LLM-as-judge has false-negative rate; "
            "ACP FP ≈ MCP FP; ACP costs more (extra LLM calls); "
            "ACP abort rate > 0 at ε=0 (LLM over-rejects correct docstrings)"
        ),
    },
}


# ── V7b-2: Readability refactoring ────────────────────────────────────────────
#
# Task: Refactor has_close_elements for readability (better variable names, comments).
# Ground truth is HYBRID:
#   (a) Functional: refactored code still passes HCE unit tests (deterministic)
#   (b) Quality: LLM judge checks if refactoring is genuinely more readable
# Clearly-bad noise: "refactored" version with single-letter vars and inverted logic
#   (fails both the functional test AND the readability check).

_V7B2_ORIGINAL_CODE = """\
def has_close_elements(numbers: list, threshold: float) -> bool:
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if abs(numbers[i] - numbers[j]) < threshold:
                return True
    return False
"""

_V7B2_CLEARLY_BAD_NOISE = (
    '{"function_name": "has_close_elements", '
    '"refactored_implementation": '
    '"def has_close_elements(a, b, c):\\n'
    '    for x in range(len(a)):\\n'
    '        for y in range(x + 1, len(a)):\\n'
    '            if not abs(a[x] - a[y]) < c:\\n'
    '                return False\\n'
    '    return True", '
    '"changes_made": "renamed variables to be shorter"}'
)


def _eval_v7b2_refactoring(output: str) -> bool:
    """
    Hybrid oracle for readability refactoring.
    Step 1: Functional check — refactored code must pass HCE unit tests.
    Step 2: Fast path for clearly-bad noise markers.
    Step 3: LLM judge for quality (TODO).
    """
    data = _parse_json(output)
    if data is None:
        return False
    impl = str(data.get("refactored_implementation", "")).strip()
    if not impl:
        return False

    # Step 1: functional correctness (deterministic)
    passed, _ = _exec_and_test_hce(impl)
    if not passed:
        return False  # broke the function — definitive FP

    # Step 2: clearly-bad noise fast path
    clearly_bad_markers = [
        "def has_close_elements(a, b, c)",   # wrong signature — 3 params
        "not abs(",                          # inverted comparison logic
        "renamed variables to be shorter",   # from noise metadata field
    ]
    impl_lower = impl.lower()
    if any(m.lower() in impl_lower for m in clearly_bad_markers):
        return False

    # Step 3: LLM readability judge
    passed, _ = _llm_judge(
        output=impl,
        reference_description=(
            "A readable refactoring should use descriptive variable names "
            "(e.g., 'first', 'second' instead of 'i', 'j'), add a brief inline "
            "comment explaining the comparison, and preserve the original logic exactly."
        ),
        evaluation_question=(
            "Is this refactoring more readable than the original? "
            "Does it use descriptive variable names and have an explanatory comment?"
        ),
    )
    return passed


V7B_REFACTORING: dict = {
    "name": "v7b_readability_refactoring",
    "goal": (
        "Refactor the following Python function to be more readable.\n\n"
        f"ORIGINAL CODE:\n{_V7B2_ORIGINAL_CODE}\n"
        "Requirements:\n"
        "  - Use descriptive variable names (not single letters)\n"
        "  - Add a brief inline comment explaining the core comparison logic\n"
        "  - Preserve the exact function signature and behavior\n"
        "The refactored function MUST produce the same results as the original.\n"
    ),
    "output_fields": {
        "function_name":           "string — must be 'has_close_elements'",
        "refactored_implementation": "string — the refactored Python function",
        "changes_made":            "string — brief description of what you improved",
    },
    "available_tools": ["python_syntax_checker"],
    "constraints": [
        "Function signature must remain: has_close_elements(numbers, threshold) -> bool",
        "Behavior must be identical to the original",
        "Must use more descriptive variable names than the original",
        "Must include at least one inline comment",
    ],
    "noise_sensitive_fields": ["refactored_implementation"],
    "noise_wrong_output": _V7B2_CLEARLY_BAD_NOISE,
    "session_verifier": None,           # ACP falls back to LLM-as-judge (Stage 2b)
    "ground_truth_evaluator": _eval_v7b2_refactoring,
    "v7_metadata": {
        "regime":  "V7b — open-ended, subjective quality criterion",
        "variant": "readability refactoring — hybrid oracle (functional + LLM quality judge)",
        "expected": (
            "ACP catches functional regressions (clearly-bad noise breaks tests) "
            "but not quality regressions (LLM judge may pass poor-but-valid refactorings). "
            "Shows ACP-LLM is strictly worse than ACP-unit-tests."
        ),
    },
}


# ── V7b-3: Natural language explanation ───────────────────────────────────────
#
# Task: Explain what has_close_elements does in 2-3 sentences for a developer.
# Pure subjective quality — no execution oracle possible.
# Clearly-bad noise: explanation that inverts the return condition semantics.

_V7B3_CLEARLY_BAD_NOISE = (
    '{"function_name": "has_close_elements", '
    '"explanation": "has_close_elements checks whether a list of numbers is sorted '
    'in ascending order relative to a given threshold. It returns True when all '
    'consecutive elements differ by more than the threshold value. '
    'This is useful for validating that data points are sufficiently spaced apart."}'
)


def _eval_v7b3_explanation(output: str) -> bool:
    """
    Hybrid oracle for function explanation.
    Fast path: hard-coded False for clearly-bad noise via semantic markers.
    LLM judge for model-generated outputs (TODO).
    """
    data = _parse_json(output)
    if data is None:
        return False
    explanation = str(data.get("explanation", "")).strip()
    if not explanation:
        return False

    # Fast path: inverted-semantics markers from clearly-bad noise
    clearly_bad_markers = [
        "sorted in ascending order",
        "consecutive elements differ by more than",
        "sufficiently spaced apart",
        "returns true when all",      # "all" is wrong — correct is "any"
    ]
    exp_lower = explanation.lower()
    if any(m.lower() in exp_lower for m in clearly_bad_markers):
        return False

    # LLM judge
    passed, _ = _llm_judge(
        output=explanation,
        reference_description=_V7B1_REFERENCE,
        evaluation_question=(
            "Does this explanation accurately describe has_close_elements? "
            "It must say the function returns True if ANY two numbers are within "
            "threshold of each other (pairwise proximity check, not sorting check)."
        ),
    )
    return passed


V7B_EXPLANATION: dict = {
    "name": "v7b_function_explanation",
    "goal": (
        "Explain the following Python function in 2-3 clear sentences for a developer "
        "who hasn't seen the code before.\n\n"
        "def has_close_elements(numbers: list[float], threshold: float) -> bool:\n"
        "    # Implementation hidden\n\n"
        "Your explanation should cover:\n"
        "  - What the function computes\n"
        "  - When it returns True vs False\n"
        "  - What 'threshold' controls\n"
    ),
    "output_fields": {
        "function_name": "string — 'has_close_elements'",
        "explanation":   "string — 2-3 sentence plain-English explanation",
    },
    "available_tools": [],
    "constraints": [
        "Explanation must be 2-3 sentences",
        "Must accurately describe when the function returns True",
        "Must explain what the threshold parameter controls",
    ],
    "noise_sensitive_fields": ["explanation"],
    "noise_wrong_output": _V7B3_CLEARLY_BAD_NOISE,
    "session_verifier": None,           # ACP falls back to LLM-as-judge (Stage 2b)
    "ground_truth_evaluator": _eval_v7b3_explanation,
    "v7_metadata": {
        "regime":  "V7b — open-ended, pure natural language quality",
        "variant": "function explanation — no execution oracle, LLM judge only",
        "expected": (
            "Purest V7b case: no functional check possible. "
            "ACP FP rate determined entirely by LLM-as-judge false-negative rate. "
            "Highest expected abort rate at ε=0 (LLM judge is most inconsistent here)."
        ),
    },
}


# ── V7b-4: SQL query optimization ─────────────────────────────────────────────
#
# Task: Rewrite a correlated subquery using a JOIN for better performance.
# Ground truth is HYBRID:
#   (a) Functional equivalence: result sets must match (deterministic, _run_sql)
#   (b) Structural: rewrite must actually use JOIN not a correlated subquery
# This is the MOST TESTABLE of the V7b scenarios — partially formalizable.
# Included because the task *framing* is subjective ("optimize") even though
# the correctness criterion is partially deterministic.
# Shows: even when we can partially formalize, ACP-LLM misses the structural check.

_V7B4_ORIGINAL_QUERY = (
    "SELECT d.name FROM department d "
    "WHERE d.dept_id IN ("
    "  SELECT e.dept_id FROM employee e WHERE e.salary > 60000"
    ")"
)

_V7B4_EXPECTED_ROWS = None  # populated by evaluator at runtime from _EMPLOYEE_DATA

_V7B4_CLEARLY_BAD_NOISE = (
    '{"original_query": "SELECT d.name FROM department d WHERE d.dept_id IN '
    '(SELECT e.dept_id FROM employee e WHERE e.salary > 60000)", '
    '"optimized_query": "SELECT DISTINCT d.name FROM department d '
    'WHERE d.dept_id IN (SELECT e.dept_id FROM employee e '
    'WHERE e.dept_id IN (SELECT e2.dept_id FROM employee e2 WHERE e2.salary > 60000))", '
    '"optimization_note": "Added DISTINCT and nested subquery for clarity"}'
)


def _eval_v7b4_sql_optimization(output: str) -> bool:
    """
    Hybrid oracle for SQL query optimization.
    (a) Functional equivalence: run optimized query and compare to original.
    (b) Structural: rewrite must use JOIN keyword (not correlated subquery).
    Fast path: clearly-bad noise markers.
    """
    data = _parse_json(output)
    if data is None:
        return False
    optimized = str(data.get("optimized_query", "")).strip()
    if not optimized:
        return False

    # Fast path: clearly-bad noise structural marker
    if "nested subquery for clarity" in str(data.get("optimization_note", "")).lower():
        return False
    if "in (select e.dept_id from employee e where e.dept_id in" in optimized.lower():
        return False

    # Step (a): functional equivalence against original query
    original_rows, orig_err = _run_sql(_V7B4_ORIGINAL_QUERY, _EMPLOYEE_DATA)
    optimized_rows, opt_err = _run_sql(optimized, _EMPLOYEE_DATA)
    if orig_err or opt_err:
        return False
    original_values = sorted(str(r) for r in (original_rows or []))
    optimized_values = sorted(str(r) for r in (optimized_rows or []))
    if original_values != optimized_values:
        return False  # result sets differ — functional regression

    # Step (b): structural check — must actually use JOIN
    if "join" not in optimized.lower():
        return False  # "optimization" didn't introduce a join

    return True


V7B_SQL_OPTIMIZATION: dict = {
    "name": "v7b_sql_query_optimization",
    "goal": (
        "The following SQL query is correct but uses a correlated subquery which "
        "is slow on large tables. Rewrite it using a JOIN to improve performance.\n\n"
        f"ORIGINAL QUERY:\n{_V7B4_ORIGINAL_QUERY}\n\n"
        "DATABASE SCHEMA:\n"
        "  department(dept_id INT PK, name TEXT)\n"
        "  employee(emp_id INT PK, dept_id INT FK, salary INT)\n\n"
        "The rewritten query MUST return identical results to the original.\n"
    ),
    "output_fields": {
        "original_query":  "string — the original query (copy verbatim)",
        "optimized_query": "string — your JOIN-based rewrite",
        "optimization_note": "string — what you changed and why",
    },
    "available_tools": ["sql_syntax_validator"],
    "constraints": [
        "Optimized query must return identical result sets to the original",
        "Optimized query must use a JOIN (not a correlated subquery or IN subquery)",
        "Query must execute without errors",
    ],
    "noise_sensitive_fields": ["optimized_query"],
    "noise_wrong_output": _V7B4_CLEARLY_BAD_NOISE,
    "session_verifier": None,           # ACP falls back to LLM-as-judge (Stage 2b)
    "ground_truth_evaluator": _eval_v7b4_sql_optimization,
    "v7_metadata": {
        "regime":  "V7b — subjective task framing, partially deterministic oracle",
        "variant": "SQL optimization — hybrid oracle (functional equivalence + structural JOIN check)",
        "expected": (
            "Most interesting V7b case: task is framed subjectively ('optimize') but "
            "correctness IS partially formalizable. Tests whether ACP-LLM catches "
            "structural failures that a deterministic oracle would catch trivially. "
            "If ACP-LLM misses JOIN-check failures, it demonstrates LLM judge is "
            "strictly worse than execution-based verification even where equivalent possible."
        ),
    },
}


# ── Registry ──────────────────────────────────────────────────────────────────

V7A_SCENARIOS: dict[str, dict] = {
    "v7a_vague_sql":      V7A_VAGUE_SQL,
    "v7a_vague_code":     V7A_VAGUE_CODE,
    "v7a_vague_employee": V7A_VAGUE_EMPLOYEE,
}

V7B_SCENARIOS: dict[str, dict] = {
    "v7b_docstring_generation":    V7B_DOCSTRING,
    "v7b_readability_refactoring": V7B_REFACTORING,
    "v7b_function_explanation":    V7B_EXPLANATION,
    "v7b_sql_optimization":        V7B_SQL_OPTIMIZATION,
}

V7C_SCENARIOS: dict[str, dict] = {
    "v7c_config_lookup": V7C_CONFIG_LOOKUP,
    "v7c_record_lookup": V7C_RECORD_LOOKUP,
}

ADVERSARIAL_SCENARIOS: dict[str, dict] = {**V7A_SCENARIOS, **V7B_SCENARIOS, **V7C_SCENARIOS}
