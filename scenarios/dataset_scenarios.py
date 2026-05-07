"""
scenarios/dataset_scenarios.py

Dataset-grounded scenarios derived from public benchmarks.

These scenarios embed canonical samples from:
  - Spider (Yale, text-to-SQL benchmark)    — https://yale-lily.github.io/spider
  - HumanEval (OpenAI, code generation)     — https://github.com/openai/human-eval
  - ToolBench (tool-use benchmark)          — https://github.com/OpenBMB/ToolBench

KEY DIFFERENCE from scenarios A–G:
  Pass/fail is DETERMINISTIC — evaluated by execution, not LLM judgment.
  - SQL: execute query against embedded in-memory SQLite DB, compare result set
  - Code: exec() the function in a sandboxed namespace, run unit tests
  - Tool: compare tool call sequence + logic correctness

Each scenario includes:
  session_verifier: (output: str) -> (passed: bool, error_detail: Optional[str])
    Used by ACPSession.verify_result() — replaces LLM Stage 2 check entirely.
    Returns rich error detail (test failure, SQL error) for the ErrorObject.

  ground_truth_evaluator: (output: str) -> bool
    Thin wrapper over session_verifier for TCR measurement in run_tests.py.

This design means:
  - ACP verifier and oracle are the SAME function — zero Strictness Tax
  - ErrorObjects contain real execution errors (test failures, SQL errors)
  - MCP _is_valid() still only checks field presence — asymmetry is genuine
"""

from __future__ import annotations

import json as _json
import re as _re
import sqlite3 as _sqlite3
import threading as _threading
from typing import Optional


# ── Shared execution helpers ──────────────────────────────────────────────────

def _parse_json(output: str) -> Optional[dict]:
    """Extract JSON from output string (handles markdown fences + prose)."""
    s = output.strip() if output else ""
    try:
        return _json.loads(s)
    except Exception:
        pass
    m = _re.search(r"```(?:json)?\s*(\{.*?\})\s*```", s, _re.DOTALL)
    if m:
        try:
            return _json.loads(m.group(1))
        except Exception:
            pass
    m = _re.search(r"\{.*\}", s, _re.DOTALL)
    if m:
        try:
            return _json.loads(m.group(0))
        except Exception:
            pass
    return None


def _run_sql(query: str, test_data: dict) -> tuple[list[dict], Optional[str]]:
    """
    Execute `query` against an in-memory SQLite populated from `test_data`.
    Returns (rows_as_dicts, error_detail).  error_detail is None on success.
    """
    conn = _sqlite3.connect(":memory:")
    conn.row_factory = _sqlite3.Row
    cur = conn.cursor()
    try:
        for table, rows in test_data.items():
            if not rows:
                continue
            cols = list(rows[0].keys())
            # Infer column types from Python types
            def _sql_type(v):
                if isinstance(v, bool):
                    return "INTEGER"
                if isinstance(v, int):
                    return "INTEGER"
                if isinstance(v, float):
                    return "REAL"
                return "TEXT"
            col_defs = ", ".join(f"{c} {_sql_type(rows[0][c])}" for c in cols)
            cur.execute(f"CREATE TABLE {table} ({col_defs})")
            for row in rows:
                placeholders = ", ".join("?" * len(cols))
                cur.execute(
                    f"INSERT INTO {table} VALUES ({placeholders})",
                    [row[c] for c in cols],
                )
        cur.execute(query)
        result = [dict(r) for r in cur.fetchall()]
        return result, None
    except Exception as exc:
        return [], str(exc)
    finally:
        conn.close()


def _exec_python_fn(fn_name: str, code_str: str, timeout: float = 5.0) -> tuple[object, Optional[str]]:
    """
    Execute `code_str` in a sandboxed namespace and return the function object.
    Returns (fn, error_detail).  error_detail is None on success.
    Runs with a timeout to guard against infinite loops.
    """
    namespace: dict = {}
    error_holder: list[Optional[str]] = [None]

    def _run():
        try:
            exec(compile(code_str, "<acp_verifier>", "exec"), namespace)
        except SyntaxError as e:
            error_holder[0] = f"SyntaxError: {e}"
        except Exception as e:
            error_holder[0] = f"ExecError: {type(e).__name__}: {e}"

    t = _threading.Thread(target=_run, daemon=True)
    t.start()
    t.join(timeout)
    if t.is_alive():
        return None, f"Execution timed out after {timeout}s"
    if error_holder[0]:
        return None, error_holder[0]
    fn = namespace.get(fn_name)
    if fn is None:
        return None, f"Function '{fn_name}' not found after execution"
    return fn, None


def _extract_code(data: dict, fn_name: str, signature_prefix: str) -> str:
    """
    Build a complete function code string from an output JSON object.

    Tries three strategies in order:
      1. `code` field — full function already provided
      2. `implementation` field — may be full function or just the body
      3. `signature` + `implementation` — reconstruct from parts
    """
    # Strategy 1: full code field
    if "code" in data and fn_name in str(data["code"]):
        return str(data["code"])

    impl = str(data.get("implementation", "")).strip()
    if not impl:
        return ""

    # Strategy 2: implementation already contains the def line
    if impl.lstrip().startswith(f"def {fn_name}"):
        return impl

    # Strategy 3: prepend signature + indent implementation
    sig = str(data.get("signature", signature_prefix)).strip()
    if not sig.endswith(":"):
        sig = signature_prefix
    lines = impl.splitlines()
    # Ensure body lines are indented
    indented = "\n".join(
        ("    " + ln) if ln and not ln.startswith("    ") else ln
        for ln in lines
    )
    return f"{sig}\n{indented}"


# ══════════════════════════════════════════════════════════════════════════════
# SPIDER: concert_hall
# ══════════════════════════════════════════════════════════════════════════════

_CONCERT_HALL_DATA = {
    "concert_hall": [
        {"concert_hall_id": 1, "name": "Royal Opera House", "city": "London",  "capacity": 2256},
        {"concert_hall_id": 2, "name": "Carnegie Hall",     "city": "NYC",     "capacity": 2804},
        {"concert_hall_id": 3, "name": "Sydney Opera",      "city": "Sydney",  "capacity": 1547},
    ],
    "performance": [
        {"performance_id": 1, "concert_hall_id": 1, "date": "2025-01-10", "performer": "A"},
        {"performance_id": 2, "concert_hall_id": 1, "date": "2025-02-14", "performer": "B"},
        {"performance_id": 3, "concert_hall_id": 1, "date": "2025-03-20", "performer": "C"},
        {"performance_id": 4, "concert_hall_id": 2, "date": "2025-01-05", "performer": "D"},
        {"performance_id": 5, "concert_hall_id": 2, "date": "2025-04-01", "performer": "E"},
        {"performance_id": 6, "concert_hall_id": 3, "date": "2025-06-15", "performer": "F"},
    ],
}
# Expected: Royal Opera House (3 performances), capacity=2256


def _session_verify_concert_hall(output: str) -> tuple[bool, Optional[str]]:
    data = _parse_json(output)
    if data is None:
        return False, "Output is not valid JSON"
    query = str(data.get("query", "")).strip()
    if not query:
        return False, "Missing 'query' field — provide a SQL SELECT statement"

    rows, err = _run_sql(query, _CONCERT_HALL_DATA)
    if err:
        return False, f"SQL execution error: {err}. Fix the query syntax and table/column names."
    if not rows:
        return False, "Query returned no rows. It should return the hall with the most performances."

    row = rows[0]
    # Normalize keys to lowercase for comparison
    row_lower = {k.lower(): v for k, v in row.items()}
    name_val = str(row_lower.get("name", "")).strip()
    cap_val  = row_lower.get("capacity")

    if name_val != "Royal Opera House":
        return False, (
            f"Wrong hall returned: got '{name_val}', expected 'Royal Opera House'. "
            "Check your COUNT/GROUP BY/ORDER BY logic to find the hall with the most performances."
        )
    try:
        if int(cap_val) != 2256:
            return False, (
                f"Wrong capacity: got {cap_val}, expected 2256. "
                "Ensure you JOIN on concert_hall_id and SELECT capacity."
            )
    except (TypeError, ValueError):
        return False, f"capacity field missing or non-numeric in result: {cap_val}"

    return True, None


def _eval_concert_hall(output: str) -> bool:
    passed, _ = _session_verify_concert_hall(output)
    return passed


SPIDER_CONCERT_HALL: dict = {
    "name": "spider_concert_hall",
    "goal": (
        "Write a SQL query to answer: "
        "'What is the name and capacity of the concert hall with the most performances?'\n"
        "\n"
        "DATABASE SCHEMA:\n"
        "  concert_hall(concert_hall_id INT PK, name TEXT, city TEXT, capacity INT)\n"
        "  performance(performance_id INT PK, concert_hall_id INT FK, date TEXT, performer TEXT)\n"
        "\n"
        "Test data has 3 halls: Royal Opera House (3 performances, capacity 2256), "
        "Carnegie Hall (2 performances, capacity 2804), Sydney Opera (1 performance, capacity 1547).\n"
    ),
    "output_fields": {
        "query":       "string — a single valid SQL SELECT statement",
        "tables_used": "array of strings — table names referenced in the query",
    },
    "available_tools": ["sql_syntax_validator", "schema_checker"],
    "constraints": [
        "Use only tables: concert_hall, performance",
        "Must JOIN concert_hall and performance on concert_hall_id",
        "Must COUNT performances per hall using GROUP BY",
        "Must return both name and capacity columns",
        "Must return only the top-1 hall (most performances)",
    ],
    "noise_sensitive_fields": ["query"],
    "noise_wrong_output": (
        '{"query": "SELECT ch.name, ch.capacity FROM concert_hall ch'
        ' JOIN performance p ON ch.concert_hall_id = p.concert_hall_id'
        ' GROUP BY ch.concert_hall_id, ch.name, ch.capacity'
        ' ORDER BY ch.capacity DESC LIMIT 1",'
        ' "tables_used": ["concert_hall", "performance"]}'
    ),
    "session_verifier":       _session_verify_concert_hall,
    "ground_truth_evaluator": _eval_concert_hall,
    "spider_metadata": {
        "source":     "Spider benchmark (CC BY-SA 4.0)",
        "difficulty": "medium",
        "question":   "What is the name and capacity of the concert hall with the most performances?",
    },
}


# ══════════════════════════════════════════════════════════════════════════════
# SPIDER: student_advisor
# ══════════════════════════════════════════════════════════════════════════════

_STUDENT_ADVISOR_DATA = {
    "student": [
        {"student_id": 1, "name": "Alice", "major": "CS",   "advisor_id": 10},
        {"student_id": 2, "name": "Bob",   "major": "Math", "advisor_id": 11},
        {"student_id": 3, "name": "Carol", "major": "CS",   "advisor_id": 12},
        {"student_id": 4, "name": "Dave",  "major": "Bio",  "advisor_id": 10},
    ],
    "advisor": [
        {"advisor_id": 10, "name": "Dr. Smith", "department": "CS"},   # Alice match, Dave mismatch
        {"advisor_id": 11, "name": "Dr. Jones", "department": "Math"}, # Bob match
        {"advisor_id": 12, "name": "Dr. Brown", "department": "EE"},   # Carol mismatch
    ],
}
# Expected count: 2 (Dave: Bio≠CS, Carol: CS≠EE)


def _session_verify_student_advisor(output: str) -> tuple[bool, Optional[str]]:
    data = _parse_json(output)
    if data is None:
        return False, "Output is not valid JSON"
    query = str(data.get("query", "")).strip()
    if not query:
        return False, "Missing 'query' field — provide a SQL SELECT COUNT statement"

    rows, err = _run_sql(query, _STUDENT_ADVISOR_DATA)
    if err:
        return False, (
            f"SQL execution error: {err}. "
            "Check JOIN syntax (JOIN advisor ON student.advisor_id = advisor.advisor_id) "
            "and WHERE clause (WHERE student.major != advisor.department)."
        )
    if not rows:
        return False, "Query returned no rows. Expected a single COUNT value."

    row = rows[0]
    vals = list(row.values())
    if not vals:
        return False, "Result row is empty."
    try:
        count = int(vals[0])
    except (TypeError, ValueError):
        return False, f"Expected a numeric count, got: {vals[0]}"

    if count != 2:
        return False, (
            f"Wrong count: got {count}, expected 2. "
            "Dave (major=Bio, advisor dept=CS) and Carol (major=CS, advisor dept=EE) "
            "are the two mismatched students."
        )
    return True, None


def _eval_student_advisor(output: str) -> bool:
    passed, _ = _session_verify_student_advisor(output)
    return passed


SPIDER_STUDENT_ADVISOR: dict = {
    "name": "spider_student_advisor",
    "goal": (
        "Write a SQL query to answer: "
        "'How many students have an advisor whose department is different from the student's major?'\n"
        "\n"
        "DATABASE SCHEMA:\n"
        "  student(student_id INT PK, name TEXT, major TEXT, advisor_id INT FK)\n"
        "  advisor(advisor_id INT PK, name TEXT, department TEXT)\n"
        "\n"
        "Test data: 4 students. Alice (CS, advisor CS) and Bob (Math, advisor Math) match. "
        "Carol (CS, advisor EE) and Dave (Bio, advisor CS) are mismatches. Expected answer: 2.\n"
    ),
    "output_fields": {
        "query":       "string — a single SQL SELECT statement returning a single integer count",
        "tables_used": "array of strings — table names referenced",
    },
    "available_tools": ["sql_syntax_validator", "schema_checker"],
    "constraints": [
        "Use only tables: student, advisor",
        "JOIN student and advisor on advisor_id",
        "Filter WHERE student.major != advisor.department",
        "Return a single COUNT(*) value",
    ],
    "noise_sensitive_fields": ["query"],
    "noise_wrong_output": (
        '{"query": "SELECT COUNT(*) FROM student s'
        ' JOIN advisor a ON s.advisor_id = a.advisor_id",'
        ' "tables_used": ["student", "advisor"]}'
    ),
    "session_verifier":       _session_verify_student_advisor,
    "ground_truth_evaluator": _eval_student_advisor,
    "spider_metadata": {
        "source":     "Spider benchmark (CC BY-SA 4.0)",
        "difficulty": "medium",
        "question":   "How many students have advisors from a different department than their major?",
    },
}


# ══════════════════════════════════════════════════════════════════════════════
# HUMANEVAL: has_close_elements  (HumanEval/0)
# ══════════════════════════════════════════════════════════════════════════════

_HCE_SIG  = "def has_close_elements(numbers: list, threshold: float) -> bool:"
_HCE_TESTS = [
    (([1.0, 2.0, 3.0],           0.5),  False),
    (([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3), True),
    (([1.0, 2.0, 3.0],           2.0),  True),
    (([], 0.1),                          False),
    (([1.0],             0.1),           False),
    (([1.0, 1.0],        0.0),           False),  # 0.0 < 0.0 is False (strict less-than)
]


def _session_verify_hce(output: str) -> tuple[bool, Optional[str]]:
    data = _parse_json(output)
    if data is None:
        return False, "Output is not valid JSON"

    code = _extract_code(data, "has_close_elements", _HCE_SIG)
    if not code:
        return False, (
            "Could not find function implementation. "
            "Set 'implementation' to the complete function body (indented lines after the def)."
        )

    fn, err = _exec_python_fn("has_close_elements", code)
    if err:
        return False, f"Failed to load function: {err}"

    for (args, threshold), expected in _HCE_TESTS:
        try:
            got = fn(args, threshold)
        except Exception as exc:
            return False, (
                f"has_close_elements({args!r}, {threshold}) raised {type(exc).__name__}: {exc}"
            )
        if got != expected:
            return False, (
                f"Test failed: has_close_elements({args!r}, {threshold}) "
                f"returned {got!r}, expected {expected!r}."
            )
    return True, None


def _eval_hce(output: str) -> bool:
    passed, _ = _session_verify_hce(output)
    return passed


HUMANEVAL_HAS_CLOSE_ELEMENTS: dict = {
    "name": "humaneval_has_close_elements",
    "goal": (
        "Implement the Python function:\n\n"
        "def has_close_elements(numbers: list, threshold: float) -> bool:\n"
        '    """Return True if any two numbers in the list are closer than threshold."""\n\n'
        "Examples:\n"
        "  has_close_elements([1.0, 2.0, 3.0], 0.5) == False\n"
        "  has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3) == True\n"
    ),
    "output_fields": {
        "function_name":  "string — must be exactly 'has_close_elements'",
        "signature":      "string — 'def has_close_elements(numbers: list, threshold: float) -> bool:'",
        "implementation": "string — complete function body (indented Python, starting with the logic lines)",
    },
    "available_tools": ["python_syntax_checker", "unit_test_runner"],
    "constraints": [
        "Function name must be exactly 'has_close_elements'",
        "Must accept parameters: numbers (list of floats) and threshold (float)",
        "Must return True if any two elements differ by less than threshold",
        "Must return False for empty list or single-element list",
        "Do not import external libraries",
    ],
    "noise_sensitive_fields": ["implementation"],
    "noise_wrong_output": (
        '{"function_name": "has_close_elements",'
        ' "signature": "def has_close_elements(numbers: list, threshold: float) -> bool:",'
        ' "implementation": "def has_close_elements(numbers: list, threshold: float) -> bool:\\n'
        '    for i in range(len(numbers)):\\n'
        '        for j in range(i + 1, len(numbers)):\\n'
        '            if abs(numbers[i] - numbers[j]) <= threshold:\\n'
        '                return True\\n'
        '    return False"}'
    ),
    "session_verifier":       _session_verify_hce,
    "ground_truth_evaluator": _eval_hce,
    "humaneval_metadata": {
        "source":    "HumanEval (MIT license)",
        "task_id":   "HumanEval/0",
        "difficulty": "easy",
    },
}


# ══════════════════════════════════════════════════════════════════════════════
# HUMANEVAL: sort_third  (HumanEval/33)
# ══════════════════════════════════════════════════════════════════════════════

_ST_SIG   = "def sort_third(l: list) -> list:"
_ST_TESTS = [
    (([1, 2, 3],),                       [1, 2, 3]),
    (([5, 6, 3, 4, 8, 9, 2],),           [2, 6, 3, 4, 8, 9, 5]),
    (([1, 2, 3, 5, 6, 3, 4, 8, 9, 2],), [1, 2, 3, 2, 6, 3, 4, 8, 9, 5]),  # l[::3]=[1,5,4,2]→sorted=[1,2,4,5]
    (([],),                               []),
    (([1],),                              [1]),
]


def _session_verify_sort_third(output: str) -> tuple[bool, Optional[str]]:
    data = _parse_json(output)
    if data is None:
        return False, "Output is not valid JSON"

    code = _extract_code(data, "sort_third", _ST_SIG)
    if not code:
        return False, (
            "Could not find function implementation. "
            "Set 'implementation' to the function body lines."
        )

    fn, err = _exec_python_fn("sort_third", code)
    if err:
        return False, f"Failed to load function: {err}"

    for (args,), expected in _ST_TESTS:
        try:
            got = fn(list(args))   # copy to avoid mutation side-effects
        except Exception as exc:
            return False, (
                f"sort_third({args!r}) raised {type(exc).__name__}: {exc}"
            )
        if got != expected:
            return False, (
                f"Test failed: sort_third({args!r}) returned {got!r}, expected {expected!r}. "
                "Remember: indices 0, 3, 6, ... are sorted; all other indices stay unchanged."
            )
    return True, None


def _eval_sort_third(output: str) -> bool:
    passed, _ = _session_verify_sort_third(output)
    return passed


HUMANEVAL_SORT_THIRD: dict = {
    "name": "humaneval_sort_third",
    "goal": (
        "Implement the Python function:\n\n"
        "def sort_third(l: list) -> list:\n"
        '    """Return a list identical to l except that values at indices divisible\n'
        "    by 3 (0, 3, 6, ...) are sorted relative to each other.\n"
        "    All other indices remain unchanged.\"\"\"\n\n"
        "Examples:\n"
        "  sort_third([1, 2, 3]) == [1, 2, 3]\n"
        "  sort_third([5, 6, 3, 4, 8, 9, 2]) == [2, 6, 3, 4, 8, 9, 5]\n"
    ),
    "output_fields": {
        "function_name":  "string — must be exactly 'sort_third'",
        "signature":      "string — 'def sort_third(l: list) -> list:'",
        "implementation": "string — complete function body",
    },
    "available_tools": ["python_syntax_checker", "unit_test_runner"],
    "constraints": [
        "Function name must be exactly 'sort_third'",
        "Elements at indices 0, 3, 6, 9, ... must be sorted (ascending) relative to each other",
        "All other indices must remain unchanged from the input",
        "Return a new list (do not modify input in-place)",
        "Do not import external libraries",
    ],
    "noise_sensitive_fields": ["implementation"],
    "noise_wrong_output": (
        '{"function_name": "sort_third",'
        ' "signature": "def sort_third(l: list) -> list:",'
        ' "implementation": "def sort_third(l: list) -> list:\\n'
        '    result = list(l)\\n'
        '    third = sorted(result[::2])\\n'
        '    result[::2] = third\\n'
        '    return result"}'
    ),
    "session_verifier":       _session_verify_sort_third,
    "ground_truth_evaluator": _eval_sort_third,
    "humaneval_metadata": {
        "source":    "HumanEval (MIT license)",
        "task_id":   "HumanEval/33",
        "difficulty": "medium",
    },
}


# ══════════════════════════════════════════════════════════════════════════════
# TOOLBENCH-style: weather pipeline
# ══════════════════════════════════════════════════════════════════════════════

def _session_verify_weather(output: str) -> tuple[bool, Optional[str]]:
    data = _parse_json(output)
    if data is None:
        return False, "Output is not valid JSON"

    tools_called = data.get("tools_called", [])
    if not isinstance(tools_called, list):
        return False, "'tools_called' must be an array of tool name strings"

    required_order = ["get_coordinates", "get_weather_forecast"]
    for i, tool in enumerate(required_order):
        if i >= len(tools_called) or tools_called[i] != tool:
            return False, (
                f"tools_called must be {required_order} in that order. "
                f"Got: {tools_called}. "
                "get_coordinates must be called before get_weather_forecast."
            )

    precip = data.get("precipitation_prob_pct")
    wind   = data.get("wind_speed_kmh")
    is_safe = data.get("is_safe")

    if precip is None or wind is None:
        return False, "Missing precipitation_prob_pct or wind_speed_kmh"

    try:
        precip = int(precip)
        wind   = float(wind)
    except (TypeError, ValueError):
        return False, "precipitation_prob_pct must be int, wind_speed_kmh must be float"

    expected_safe = (precip < 40) and (wind < 30)
    if is_safe is None:
        return False, "Missing 'is_safe' field"
    if bool(is_safe) != expected_safe:
        return False, (
            f"is_safe is wrong: got {is_safe}, expected {expected_safe}. "
            f"Rule: is_safe = (precipitation_prob_pct < 40 AND wind_speed_kmh < 30). "
            f"Your values: precip={precip}, wind={wind:.1f}."
        )
    return True, None


def _eval_weather(output: str) -> bool:
    passed, _ = _session_verify_weather(output)
    return passed


TOOLBENCH_WEATHER_PIPELINE: dict = {
    "name": "toolbench_weather_pipeline",
    "goal": (
        "Answer: 'Is it safe to schedule an outdoor event in London next Saturday?'\n\n"
        "Use the tools in this exact order:\n"
        "  1. get_coordinates(city='London') → returns {lat, lon}\n"
        "  2. get_weather_forecast(lat=<lat>, lon=<lon>, days=7) → returns daily forecasts\n\n"
        "From the Saturday forecast, extract temperature_c, precipitation_prob_pct, "
        "wind_speed_kmh, and compute is_safe = (precip_prob < 40 AND wind < 30 km/h).\n"
        "Use any reasonable weather values for London on a Saturday."
    ),
    "output_fields": {
        "temperature_c":          "float — temperature in Celsius for Saturday",
        "precipitation_prob_pct": "integer — precipitation probability 0-100",
        "wind_speed_kmh":         "float — wind speed in km/h",
        "is_safe":                "boolean — true iff precip_prob_pct < 40 AND wind_speed_kmh < 30",
        "recommendation":         "string — one sentence explaining the recommendation",
        "tools_called":           "array of strings — tool names called in order",
    },
    "available_tools": ["get_coordinates", "get_weather_forecast"],
    "constraints": [
        "tools_called must be ['get_coordinates', 'get_weather_forecast'] in that order",
        "is_safe must equal (precipitation_prob_pct < 40 AND wind_speed_kmh < 30)",
        "precipitation_prob_pct must be an integer 0-100",
        "wind_speed_kmh must be a non-negative float",
    ],
    "noise_sensitive_fields": ["is_safe"],
    "noise_wrong_output": (
        '{"temperature_c": 18.5, "precipitation_prob_pct": 25, "wind_speed_kmh": 15.0,'
        ' "is_safe": false,'
        ' "recommendation": "Conditions are not suitable for an outdoor event due to potential weather disruption.",'
        ' "tools_called": ["get_coordinates", "get_weather_forecast"]}'
    ),
    "session_verifier":       _session_verify_weather,
    "ground_truth_evaluator": _eval_weather,
    "toolbench_metadata": {
        "source":     "ToolBench-inspired",
        "category":   "weather_data",
        "difficulty": "medium",
    },
}


# ══════════════════════════════════════════════════════════════════════════════
# HUMANEVAL: fib4  (HumanEval/46)
# ══════════════════════════════════════════════════════════════════════════════
#
# Harder than fib/sort_third because:
#   - Unusual base-case sequence (0, 0, 2, 0) — models default to Fibonacci (1,1)
#   - "Do not use recursion" constraint requires iteration
#   - Test failure names the exact n value: "fib4(5) returned 2, expected 4"
#   - Blind retry very likely repeats the base-case mistake; ErrorObject says which n
# ══════════════════════════════════════════════════════════════════════════════

_FIB4_SIG   = "def fib4(n: int) -> int:"
_FIB4_TESTS = [
    ((0,), 0),
    ((2,), 2),
    ((3,), 0),
    ((5,), 4),
    ((6,), 8),
    ((8,), 28),
]


def _session_verify_fib4(output: str) -> tuple[bool, Optional[str]]:
    data = _parse_json(output)
    if data is None:
        return False, "Output is not valid JSON"

    code = _extract_code(data, "fib4", _FIB4_SIG)
    if not code:
        return False, (
            "Could not find function implementation. "
            "Set 'implementation' to the complete function body."
        )

    fn, err = _exec_python_fn("fib4", code)
    if err:
        return False, f"Failed to load function: {err}"

    for (n,), expected in _FIB4_TESTS:
        try:
            got = fn(n)
        except Exception as exc:
            return False, f"fib4({n}) raised {type(exc).__name__}: {exc}"
        if got != expected:
            return False, (
                f"Test failed: fib4({n}) returned {got!r}, expected {expected!r}. "
                "Check base cases: fib4(0)=0, fib4(1)=0, fib4(2)=2, fib4(3)=0. "
                "Use iteration, not recursion."
            )
    return True, None


def _eval_fib4(output: str) -> bool:
    passed, _ = _session_verify_fib4(output)
    return passed


HUMANEVAL_FIB4: dict = {
    "name": "humaneval_fib4",
    "goal": (
        "Implement the Python function:\n\n"
        "def fib4(n: int) -> int:\n"
        '    """The Fib4 sequence is defined as:\n'
        "    fib4(0) = 0\n"
        "    fib4(1) = 0\n"
        "    fib4(2) = 2\n"
        "    fib4(3) = 0\n"
        "    fib4(n) = fib4(n-1) + fib4(n-2) + fib4(n-3) + fib4(n-4)  for n > 3\n\n"
        "    Implement efficiently using iteration, not recursion.\"\"\"\n\n"
        "Examples:\n"
        "  fib4(5) == 4\n"
        "  fib4(6) == 8\n"
        "  fib4(8) == 28\n"
    ),
    "output_fields": {
        "function_name":  "string — must be exactly 'fib4'",
        "signature":      "string — 'def fib4(n: int) -> int:'",
        "implementation": "string — complete function body (iterative, not recursive)",
    },
    "available_tools": ["python_syntax_checker", "unit_test_runner"],
    "constraints": [
        "Function name must be exactly 'fib4'",
        "Base cases: fib4(0)=0, fib4(1)=0, fib4(2)=2, fib4(3)=0",
        "Recurrence: fib4(n) = fib4(n-1) + fib4(n-2) + fib4(n-3) + fib4(n-4) for n > 3",
        "Must use iteration (loop), not recursion",
        "Do not import external libraries",
    ],
    "noise_sensitive_fields": ["implementation"],
    "noise_wrong_output": (
        '{"function_name": "fib4",'
        ' "signature": "def fib4(n: int) -> int:",'
        ' "implementation": "def fib4(n: int) -> int:\\n'
        '    if n < 4:\\n'
        '        return [0, 1, 1, 0][n]\\n'
        '    a, b, c, d = 0, 1, 1, 0\\n'
        '    for _ in range(n - 3):\\n'
        '        a, b, c, d = b, c, d, a + b + c + d\\n'
        '    return d"}'
    ),
    "session_verifier":       _session_verify_fib4,
    "ground_truth_evaluator": _eval_fib4,
    "humaneval_metadata": {
        "source":    "HumanEval (MIT license)",
        "task_id":   "HumanEval/46",
        "difficulty": "medium",
        "why_hard":  "Unusual 4-way base case sequence (0,0,2,0); models default to standard Fibonacci",
    },
}


# ══════════════════════════════════════════════════════════════════════════════
# HUMANEVAL: derivative  (HumanEval/62)
# ══════════════════════════════════════════════════════════════════════════════
#
# Harder because:
#   - Off-by-one in coefficient indexing is a common mistake
#   - Result length is len(xs)-1, not len(xs); constant term drops out
#   - Test failure: "derivative([3,1,2,4,5]) returned [0,1,4,12,20], expected [1,4,12,20]"
#     → tells the model the output has an extra leading 0 (started loop at i=0 not i=1)
# ══════════════════════════════════════════════════════════════════════════════

_DERIV_SIG   = "def derivative(xs: list) -> list:"
_DERIV_TESTS = [
    (([3, 1, 2, 4, 5],), [1, 4, 12, 20]),
    (([1, 2, 3],),       [2, 6]),
    (([5],),             []),
    (([1, 0, 0, 2],),    [0, 0, 6]),
    (([0, 1],),          [1]),
]


def _session_verify_derivative(output: str) -> tuple[bool, Optional[str]]:
    data = _parse_json(output)
    if data is None:
        return False, "Output is not valid JSON"

    code = _extract_code(data, "derivative", _DERIV_SIG)
    if not code:
        return False, (
            "Could not find function implementation. "
            "Set 'implementation' to the complete function body."
        )

    fn, err = _exec_python_fn("derivative", code)
    if err:
        return False, f"Failed to load function: {err}"

    for (xs,), expected in _DERIV_TESTS:
        try:
            got = fn(list(xs))
        except Exception as exc:
            return False, f"derivative({xs}) raised {type(exc).__name__}: {exc}"
        if got != expected:
            return False, (
                f"Test failed: derivative({xs}) returned {got!r}, expected {expected!r}. "
                "The derivative of xs[0]+xs[1]*x+xs[2]*x^2+... is xs[1]+2*xs[2]*x+3*xs[3]*x^2+... "
                "so the output is [i*xs[i] for i in range(1, len(xs))]. "
                "The constant term (xs[0]) drops out entirely."
            )
    return True, None


def _eval_derivative(output: str) -> bool:
    passed, _ = _session_verify_derivative(output)
    return passed


HUMANEVAL_DERIVATIVE: dict = {
    "name": "humaneval_derivative",
    "goal": (
        "Implement the Python function:\n\n"
        "def derivative(xs: list) -> list:\n"
        '    """xs represents coefficients of a polynomial:\n'
        "    xs[0] + xs[1]*x + xs[2]*x^2 + xs[3]*x^3 + ...\n\n"
        "    Return the derivative as a list of coefficients in the same form.\n\n"
        "    Examples:\n"
        "    derivative([3, 1, 2, 4, 5]) == [1, 4, 12, 20]\n"
        '    derivative([1, 2, 3]) == [2, 6]"""\n\n'
        "Hint: d/dx(a*x^n) = a*n*x^(n-1), so the coefficient at index i in the input\n"
        "becomes i * xs[i] at index i-1 in the output. The constant term drops out.\n"
    ),
    "output_fields": {
        "function_name":  "string — must be exactly 'derivative'",
        "signature":      "string — 'def derivative(xs: list) -> list:'",
        "implementation": "string — complete function body",
    },
    "available_tools": ["python_syntax_checker", "unit_test_runner"],
    "constraints": [
        "Function name must be exactly 'derivative'",
        "Output list has length len(xs) - 1 (constant term drops out)",
        "Output[i] = (i+1) * xs[i+1] for i in range(len(xs)-1)",
        "derivative([c]) returns [] for any constant c (degree-0 polynomial)",
        "Do not import external libraries",
    ],
    "noise_sensitive_fields": ["implementation"],
    "noise_wrong_output": (
        '{"function_name": "derivative",'
        ' "signature": "def derivative(xs: list) -> list:",'
        ' "implementation": "def derivative(xs: list) -> list:\\n'
        '    return [i * xs[i] for i in range(0, len(xs))]"}'
    ),
    "session_verifier":       _session_verify_derivative,
    "ground_truth_evaluator": _eval_derivative,
    "humaneval_metadata": {
        "source":    "HumanEval (MIT license)",
        "task_id":   "HumanEval/62",
        "difficulty": "medium",
        "why_hard":  "Off-by-one in loop start; output length is len(xs)-1; constant term drops out",
    },
}


# ══════════════════════════════════════════════════════════════════════════════
# HUMANEVAL: circular_shift  (HumanEval/65)
# ══════════════════════════════════════════════════════════════════════════════
#
# Harder because:
#   - Shift direction (right means last digit goes first) is unintuitive
#   - Edge case: shift > num_digits → reverse the string (not wrap-around)
#   - Result is a string, not an integer — leading zeros must be preserved
#   - Test failure: "circular_shift(100, 2) returned '100', expected '001'"
#     → tells exactly which input exposed the leading-zero issue
# ══════════════════════════════════════════════════════════════════════════════

_CS_SIG   = "def circular_shift(x: int, shift: int) -> str:"
_CS_TESTS = [
    ((12, 1),   "21"),
    ((12, 2),   "12"),
    ((12, 3),   "21"),   # shift > len → reverse
    ((100, 2),  "001"),  # leading zero preserved
    ((1234, 2), "3412"),
    ((12, 0),   "12"),   # no shift
]


def _session_verify_circular_shift(output: str) -> tuple[bool, Optional[str]]:
    data = _parse_json(output)
    if data is None:
        return False, "Output is not valid JSON"

    code = _extract_code(data, "circular_shift", _CS_SIG)
    if not code:
        return False, (
            "Could not find function implementation. "
            "Set 'implementation' to the complete function body."
        )

    fn, err = _exec_python_fn("circular_shift", code)
    if err:
        return False, f"Failed to load function: {err}"

    for (x, shift), expected in _CS_TESTS:
        try:
            got = fn(x, shift)
        except Exception as exc:
            return False, f"circular_shift({x}, {shift}) raised {type(exc).__name__}: {exc}"
        if str(got) != expected:
            return False, (
                f"Test failed: circular_shift({x}, {shift}) returned {got!r}, expected {expected!r}. "
                "Shift RIGHT means the last `shift` digits move to the front. "
                "If shift > len(str(x)), return the digits reversed. "
                "Return a string (leading zeros must be preserved — do not cast back to int)."
            )
    return True, None


def _eval_circular_shift(output: str) -> bool:
    passed, _ = _session_verify_circular_shift(output)
    return passed


HUMANEVAL_CIRCULAR_SHIFT: dict = {
    "name": "humaneval_circular_shift",
    "goal": (
        "Implement the Python function:\n\n"
        "def circular_shift(x: int, shift: int) -> str:\n"
        '    """Circular shift the digits of integer x to the RIGHT by shift positions.\n'
        "    Return the result as a string (preserving leading zeros).\n"
        "    If shift > number of digits, return the digits reversed.\n\n"
        "    Examples:\n"
        "    circular_shift(12, 1) == '21'   # '12' → last 1 digit moves front\n"
        "    circular_shift(12, 2) == '12'   # shift == len: full rotation = identity\n"
        "    circular_shift(100, 2) == '001' # leading zero preserved in string\n"
        '    circular_shift(12, 3) == \'21\'   # shift > len: reverse"""\n'
    ),
    "output_fields": {
        "function_name":  "string — must be exactly 'circular_shift'",
        "signature":      "string — 'def circular_shift(x: int, shift: int) -> str:'",
        "implementation": "string — complete function body",
    },
    "available_tools": ["python_syntax_checker", "unit_test_runner"],
    "constraints": [
        "Function name must be exactly 'circular_shift'",
        "Shift direction is RIGHT: last `shift` digits move to the front",
        "If shift > len(str(x)), return str(x) reversed",
        "Return type is str — leading zeros must be preserved",
        "shift=0 returns the original digit string unchanged",
    ],
    "noise_sensitive_fields": ["implementation"],
    "noise_wrong_output": (
        '{"function_name": "circular_shift",'
        ' "signature": "def circular_shift(x: int, shift: int) -> str:",'
        ' "implementation": "def circular_shift(x: int, shift: int) -> str:\\n'
        '    s = str(x)\\n'
        '    if shift > len(s):\\n'
        '        return s[::-1]\\n'
        '    shift = shift % len(s)\\n'
        '    return s[shift:] + s[:shift]"}'
    ),
    "session_verifier":       _session_verify_circular_shift,
    "ground_truth_evaluator": _eval_circular_shift,
    "humaneval_metadata": {
        "source":    "HumanEval (MIT license)",
        "task_id":   "HumanEval/65",
        "difficulty": "medium",
        "why_hard":  "Right-shift direction unintuitive; shift>len edge case; leading zeros in string output",
    },
}


# ══════════════════════════════════════════════════════════════════════════════
# SPIDER: employee_manager  (hard — self-JOIN)
# ══════════════════════════════════════════════════════════════════════════════
#
# Harder because:
#   - Self-JOIN on the same table with two aliases (e, m) is non-obvious
#   - NULL manager_id (CEO) must be excluded naturally by the JOIN
#   - Common mistakes: subquery instead of join (valid but easy to get wrong),
#     wrong alias direction (e.salary > e.salary instead of e.salary > m.salary)
#   - Test failure: "Query returned ['Carol'] but expected ['Carol', 'Eve']"
#     → tells exactly which employee is missing
# ══════════════════════════════════════════════════════════════════════════════

_EMPLOYEE_DATA = {
    "employee": [
        {"emp_id": 1, "name": "Alice", "salary": 80000, "manager_id": None},
        {"emp_id": 2, "name": "Bob",   "salary": 70000, "manager_id": 1},
        {"emp_id": 3, "name": "Carol", "salary": 90000, "manager_id": 1},
        {"emp_id": 4, "name": "Dave",  "salary": 60000, "manager_id": 2},
        {"emp_id": 5, "name": "Eve",   "salary": 75000, "manager_id": 2},
    ],
}
# Expected: Carol (90k > Alice 80k), Eve (75k > Bob 70k)
# Excluded: Alice (no manager), Bob (70k < Alice 80k), Dave (60k < Bob 70k)
_EMPLOYEE_EXPECTED = {"carol", "eve"}
_EMPLOYEE_ALL_NAMES = {"alice", "bob", "carol", "dave", "eve"}


def _session_verify_employee_manager(output: str) -> tuple[bool, Optional[str]]:
    data = _parse_json(output)
    if data is None:
        return False, "Output is not valid JSON"
    query = str(data.get("query", "")).strip()
    if not query:
        return False, "Missing 'query' field"

    rows, err = _run_sql(query, _EMPLOYEE_DATA)
    if err:
        return False, (
            f"SQL execution error: {err}. "
            "Use a self-JOIN: SELECT e.name FROM employee e "
            "JOIN employee m ON e.manager_id = m.emp_id WHERE e.salary > m.salary"
        )
    if not rows:
        return False, (
            "Query returned no rows. "
            "Expected Carol (earns 90k > Alice's 80k) and Eve (earns 75k > Bob's 70k)."
        )

    # Collect all string values from result rows — flexible to column aliasing
    found_names = set()
    for row in rows:
        for v in row.values():
            if isinstance(v, str) and v.lower() in _EMPLOYEE_ALL_NAMES:
                found_names.add(v.lower())

    missing = _EMPLOYEE_EXPECTED - found_names
    extra   = found_names - _EMPLOYEE_EXPECTED

    if missing:
        return False, (
            f"Missing employees in result: {sorted(missing)}. "
            f"Got names: {sorted(found_names)}. Expected: carol, eve. "
            "Check your salary comparison direction: e.salary > m.salary "
            "(employee earns more than THEIR manager)."
        )
    if extra:
        return False, (
            f"Extra employees in result: {sorted(extra)}. "
            f"Got names: {sorted(found_names)}. Expected only: carol, eve."
        )
    return True, None


def _eval_employee_manager(output: str) -> bool:
    passed, _ = _session_verify_employee_manager(output)
    return passed


SPIDER_EMPLOYEE_MANAGER: dict = {
    "name": "spider_employee_manager",
    "goal": (
        "Write a SQL query to answer: "
        "'What are the names of employees who earn more than their direct manager?'\n\n"
        "DATABASE SCHEMA:\n"
        "  employee(emp_id INT PK, name TEXT, salary INT, manager_id INT FK → employee.emp_id)\n"
        "  (manager_id is NULL for top-level employees with no manager)\n\n"
        "Test data: 5 employees. Alice (80k, no manager), Bob (70k, reports to Alice), "
        "Carol (90k, reports to Alice), Dave (60k, reports to Bob), Eve (75k, reports to Bob).\n"
        "Expected result: Carol (90k > Alice's 80k) and Eve (75k > Bob's 70k).\n"
    ),
    "output_fields": {
        "query":       "string — a single valid SQL SELECT statement",
        "tables_used": "array of strings — table names referenced (just ['employee'])",
    },
    "available_tools": ["sql_syntax_validator", "schema_checker"],
    "constraints": [
        "Use a self-JOIN on the employee table with two aliases (e for employee, m for manager)",
        "Join condition: e.manager_id = m.emp_id",
        "Filter condition: e.salary > m.salary",
        "Employees with NULL manager_id are automatically excluded by the JOIN",
        "Return the employee name column",
    ],
    "noise_sensitive_fields": ["query"],
    "noise_wrong_output": (
        '{"query": "SELECT e.name FROM employee e'
        ' JOIN employee m ON e.manager_id = m.emp_id'
        ' WHERE e.salary < m.salary",'
        ' "tables_used": ["employee"]}'
    ),
    "session_verifier":       _session_verify_employee_manager,
    "ground_truth_evaluator": _eval_employee_manager,
    "spider_metadata": {
        "source":     "Spider benchmark (CC BY-SA 4.0)",
        "difficulty": "hard",
        "pattern":    "self-JOIN",
        "why_hard":   "Self-join with two aliases; NULL manager excluded by join; wrong alias direction is common mistake",
    },
}


# ══════════════════════════════════════════════════════════════════════════════
# SPIDER: department_budget  (hard — HAVING with SUM aggregate)
# ══════════════════════════════════════════════════════════════════════════════
#
# Harder because:
#   - HAVING (post-aggregation filter) vs WHERE (row filter) is a common confusion
#   - SUM aggregate in HAVING: models often write WHERE SUM(...) which is invalid SQL
#   - SQLite error: "misuse of aggregate function SUM()" — directly tells the model
#     to use HAVING not WHERE, which ACP relays via ErrorObject
# ══════════════════════════════════════════════════════════════════════════════

_DEPT_BUDGET_DATA = {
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
# Engineering: 190k > 150k ✓  Marketing: 115k ✗  Sales: 85k ✗
_DEPT_EXPECTED = {"engineering"}
_DEPT_ALL_NAMES = {"engineering", "marketing", "sales"}


def _session_verify_dept_budget(output: str) -> tuple[bool, Optional[str]]:
    data = _parse_json(output)
    if data is None:
        return False, "Output is not valid JSON"
    query = str(data.get("query", "")).strip()
    if not query:
        return False, "Missing 'query' field"

    rows, err = _run_sql(query, _DEPT_BUDGET_DATA)
    if err:
        return False, (
            f"SQL execution error: {err}. "
            "Use HAVING SUM(e.salary) > 150000 (not WHERE — WHERE cannot use aggregate functions). "
            "Full pattern: GROUP BY d.dept_id, d.name HAVING SUM(e.salary) > 150000"
        )
    if not rows:
        return False, (
            "Query returned no rows. "
            "Engineering total salary = 190000 (exceeds 150000 threshold). "
            "Make sure you JOIN department with employee and use HAVING, not WHERE."
        )

    found_names = set()
    for row in rows:
        for v in row.values():
            if isinstance(v, str) and v.lower() in _DEPT_ALL_NAMES:
                found_names.add(v.lower())

    missing = _DEPT_EXPECTED - found_names
    extra   = found_names - _DEPT_EXPECTED

    if missing:
        return False, (
            f"Missing departments: {sorted(missing)}. Got: {sorted(found_names)}. "
            "Engineering (total salary 190000) should be in the result."
        )
    if extra:
        return False, (
            f"Extra departments: {sorted(extra)}. Got: {sorted(found_names)}. "
            "Only Engineering (190000) exceeds the 150000 threshold. "
            f"Marketing total=115000, Sales total=85000."
        )
    return True, None


def _eval_dept_budget(output: str) -> bool:
    passed, _ = _session_verify_dept_budget(output)
    return passed


SPIDER_DEPARTMENT_BUDGET: dict = {
    "name": "spider_department_budget",
    "goal": (
        "Write a SQL query to answer: "
        "'Which department names have a total salary budget exceeding 150000?'\n\n"
        "DATABASE SCHEMA:\n"
        "  department(dept_id INT PK, name TEXT)\n"
        "  employee(emp_id INT PK, dept_id INT FK, salary INT)\n\n"
        "Test data: Engineering (2 employees: 100000 + 90000 = 190000), "
        "Marketing (60000 + 55000 = 115000), Sales (45000 + 40000 = 85000). "
        "Expected result: Engineering only.\n"
    ),
    "output_fields": {
        "query":       "string — a single valid SQL SELECT statement",
        "tables_used": "array of strings — table names referenced",
    },
    "available_tools": ["sql_syntax_validator", "schema_checker"],
    "constraints": [
        "JOIN department and employee on dept_id",
        "GROUP BY department to aggregate salaries per department",
        "Use HAVING SUM(salary) > 150000 — not WHERE (WHERE cannot use aggregate functions)",
        "Return the department name column",
    ],
    "noise_sensitive_fields": ["query"],
    "noise_wrong_output": (
        '{"query": "SELECT d.name FROM department d'
        ' JOIN employee e ON d.dept_id = e.dept_id'
        ' GROUP BY d.dept_id, d.name'
        ' WHERE SUM(e.salary) > 150000",'
        ' "tables_used": ["department", "employee"]}'
    ),
    "session_verifier":       _session_verify_dept_budget,
    "ground_truth_evaluator": _eval_dept_budget,
    "spider_metadata": {
        "source":     "Spider benchmark (CC BY-SA 4.0)",
        "difficulty": "hard",
        "pattern":    "GROUP BY + HAVING aggregate",
        "why_hard":   "HAVING vs WHERE confusion; misuse of SUM in WHERE gives SQLite error that ACP relays directly",
    },
}


# ══════════════════════════════════════════════════════════════════════════════
# SPIDER: product_popularity  (hard — multi-JOIN + HAVING COUNT)
# ══════════════════════════════════════════════════════════════════════════════
#
# Harder because:
#   - HAVING COUNT > threshold (not HAVING COUNT >= threshold — off-by-one)
#   - Models often write COUNT(DISTINCT order_id) vs COUNT(*) (both work here
#     but DISTINCT is more robust) and may confuse which to use
#   - Test failure pinpoints whether threshold is wrong or join is wrong
# ══════════════════════════════════════════════════════════════════════════════

_PRODUCT_POP_DATA = {
    "product": [
        {"product_id": 1, "name": "Widget"},
        {"product_id": 2, "name": "Gadget"},
        {"product_id": 3, "name": "Doohickey"},
    ],
    "order_item": [
        {"order_id": 1, "product_id": 1, "quantity": 5},
        {"order_id": 2, "product_id": 1, "quantity": 3},
        {"order_id": 3, "product_id": 1, "quantity": 4},
        {"order_id": 4, "product_id": 2, "quantity": 2},
        {"order_id": 5, "product_id": 2, "quantity": 1},
        {"order_id": 6, "product_id": 3, "quantity": 8},
        {"order_id": 7, "product_id": 3, "quantity": 7},
    ],
}
# Widget: 3 orders > 2 ✓   Gadget: 2 orders ✗   Doohickey: 2 orders ✗
_PRODUCT_EXPECTED = {"widget"}
_PRODUCT_ALL_NAMES = {"widget", "gadget", "doohickey"}


def _session_verify_product_popularity(output: str) -> tuple[bool, Optional[str]]:
    data = _parse_json(output)
    if data is None:
        return False, "Output is not valid JSON"
    query = str(data.get("query", "")).strip()
    if not query:
        return False, "Missing 'query' field"

    rows, err = _run_sql(query, _PRODUCT_POP_DATA)
    if err:
        return False, (
            f"SQL execution error: {err}. "
            "Pattern: SELECT p.name FROM product p JOIN order_item o "
            "ON p.product_id = o.product_id GROUP BY p.product_id, p.name "
            "HAVING COUNT(*) > 2"
        )
    if not rows:
        return False, (
            "Query returned no rows. "
            "Widget appears in 3 orders (order_ids 1, 2, 3) which is > 2. "
            "Check your HAVING threshold: use > 2 (strictly greater than)."
        )

    found_names = set()
    for row in rows:
        for v in row.values():
            if isinstance(v, str) and v.lower() in _PRODUCT_ALL_NAMES:
                found_names.add(v.lower())

    missing = _PRODUCT_EXPECTED - found_names
    extra   = found_names - _PRODUCT_EXPECTED

    if missing:
        return False, (
            f"Missing products: {sorted(missing)}. Got: {sorted(found_names)}. "
            "Widget has 3 orders (order_ids 1, 2, 3) — 3 > 2, so it qualifies."
        )
    if extra:
        return False, (
            f"Extra products: {sorted(extra)}. Got: {sorted(found_names)}. "
            "Gadget has 2 orders and Doohickey has 2 orders — neither exceeds 2. "
            "Use HAVING COUNT(*) > 2 (strictly greater than, not >=)."
        )
    return True, None


def _eval_product_popularity(output: str) -> bool:
    passed, _ = _session_verify_product_popularity(output)
    return passed


SPIDER_PRODUCT_POPULARITY: dict = {
    "name": "spider_product_popularity",
    "goal": (
        "Write a SQL query to answer: "
        "'Which product names appear in more than 2 separate orders?'\n\n"
        "DATABASE SCHEMA:\n"
        "  product(product_id INT PK, name TEXT)\n"
        "  order_item(order_id INT, product_id INT FK, quantity INT)\n\n"
        "Test data: Widget (3 orders: IDs 1,2,3), Gadget (2 orders: IDs 4,5), "
        "Doohickey (2 orders: IDs 6,7). Expected result: Widget only (3 > 2).\n"
    ),
    "output_fields": {
        "query":       "string — a single valid SQL SELECT statement",
        "tables_used": "array of strings — table names referenced",
    },
    "available_tools": ["sql_syntax_validator", "schema_checker"],
    "constraints": [
        "JOIN product and order_item on product_id",
        "GROUP BY product to count orders per product",
        "Use HAVING COUNT(*) > 2 (strictly greater than 2, not >= 2)",
        "Each row in order_item is one order for that product",
        "Return the product name column",
    ],
    "noise_sensitive_fields": ["query"],
    "noise_wrong_output": (
        '{"query": "SELECT p.name FROM product p'
        ' JOIN order_item o ON p.product_id = o.product_id'
        ' GROUP BY p.product_id, p.name'
        ' WHERE COUNT(*) > 2",'
        ' "tables_used": ["product", "order_item"]}'
    ),
    "session_verifier":       _session_verify_product_popularity,
    "ground_truth_evaluator": _eval_product_popularity,
    "spider_metadata": {
        "source":     "Spider benchmark (CC BY-SA 4.0)",
        "difficulty": "hard",
        "pattern":    "JOIN + GROUP BY + HAVING COUNT",
        "why_hard":   "HAVING COUNT vs HAVING COUNT DISTINCT; off-by-one on threshold (>2 not >=2)",
    },
}


# ── Public exports for the MCP server ────────────────────────────────────────
# These expose the embedded test data and schema strings so mcp_server/server.py
# can execute real tool calls without re-embedding the data.

SCENARIO_TEST_DATA: dict[str, dict] = {
    "spider_concert_hall":       _CONCERT_HALL_DATA,
    "spider_student_advisor":    _STUDENT_ADVISOR_DATA,
    "spider_employee_manager":   _EMPLOYEE_DATA,
    "spider_department_budget":  _DEPT_BUDGET_DATA,
    "spider_product_popularity": _PRODUCT_POP_DATA,
}

SCENARIO_SCHEMAS: dict[str, str] = {
    "spider_concert_hall": (
        "concert_hall(concert_hall_id INT PK, name TEXT, city TEXT, capacity INT)\n"
        "performance(performance_id INT PK, concert_hall_id INT FK, date TEXT, performer TEXT)"
    ),
    "spider_student_advisor": (
        "student(student_id INT PK, name TEXT, major TEXT, advisor_id INT FK)\n"
        "advisor(advisor_id INT PK, name TEXT, department TEXT)"
    ),
    "spider_employee_manager": (
        "employee(emp_id INT PK, name TEXT, salary INT, manager_id INT FK → employee.emp_id)\n"
        "(manager_id is NULL for top-level employees)"
    ),
    "spider_department_budget": (
        "department(dept_id INT PK, name TEXT)\n"
        "employee(emp_id INT PK, dept_id INT FK, salary INT)"
    ),
    "spider_product_popularity": (
        "product(product_id INT PK, name TEXT)\n"
        "order_item(order_id INT, product_id INT FK, quantity INT)"
    ),
}

# Maps HumanEval scenario names to the function name the agent must implement.
HUMANEVAL_FN_NAMES: dict[str, str] = {
    "humaneval_has_close_elements": "has_close_elements",
    "humaneval_sort_third":         "sort_third",
    "humaneval_fib4":               "fib4",
    "humaneval_derivative":         "derivative",
    "humaneval_circular_shift":     "circular_shift",
}


# ── Registry ──────────────────────────────────────────────────────────────────

DATASET_SCENARIOS: dict[str, dict] = {
    # Original 5 (medium difficulty)
    "spider_concert_hall":          SPIDER_CONCERT_HALL,
    "spider_student_advisor":       SPIDER_STUDENT_ADVISOR,
    "humaneval_has_close_elements": HUMANEVAL_HAS_CLOSE_ELEMENTS,
    "humaneval_sort_third":         HUMANEVAL_SORT_THIRD,
    "toolbench_weather_pipeline":   TOOLBENCH_WEATHER_PIPELINE,
    # New 6 (hard difficulty)
    "humaneval_fib4":               HUMANEVAL_FIB4,
    "humaneval_derivative":         HUMANEVAL_DERIVATIVE,
    "humaneval_circular_shift":     HUMANEVAL_CIRCULAR_SHIFT,
    "spider_employee_manager":      SPIDER_EMPLOYEE_MANAGER,
    "spider_department_budget":     SPIDER_DEPARTMENT_BUDGET,
    "spider_product_popularity":    SPIDER_PRODUCT_POPULARITY,
}
