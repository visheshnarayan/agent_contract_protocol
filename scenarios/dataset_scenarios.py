"""
scenarios/dataset_scenarios.py

Dataset-grounded scenarios derived from public benchmarks.

These scenarios embed canonical samples from:
  - Spider (Yale, text-to-SQL benchmark)    — https://yale-lily.github.io/spider
  - HumanEval (OpenAI, code generation)     — https://github.com/openai/human-eval
  - ToolBench (tool-use benchmark)          — https://github.com/OpenBMB/ToolBench

KEY DIFFERENCE from scenarios A–G:
  Pass/fail is DETERMINISTIC — evaluated by execution, not LLM judgment.
  - SQL: execute query against embedded test DB, compare result set
  - Code: run function against embedded unit tests
  - Tool: compare tool call sequence to reference sequence

This makes these scenarios suitable for publication-quality evidence:
  no reliance on verifier LLM subjectivity.

Each scenario includes:
  - `ground_truth_evaluator`: name of the evaluation function to call
  - `reference_answer`: the exact expected output
  - Noise targets calibrated to the known failure modes in each benchmark

Usage in run_tests.py / orchestrate.py:
  These are registered in scenarios/__init__.py alongside A–G.
  Pass `--scenarios spider_concert_hall humaneval_func_sum ...`
"""

from __future__ import annotations

# ── Spider samples ────────────────────────────────────────────────────────────
# Selected from Spider dev set (CC BY-SA 4.0 license)
# Chosen to represent JOIN, GROUP BY, subquery, and HAVING failure modes.

SPIDER_CONCERT_HALL: dict = {
    "name": "spider_concert_hall",
    "goal": (
        "Write a SQL query to answer: "
        "'What is the name and capacity of the concert hall with the most performances?'\n"
        "\n"
        "SCHEMA:\n"
        "  concert_hall(concert_hall_id INT PK, name VARCHAR, city VARCHAR, capacity INT)\n"
        "  performance(performance_id INT PK, concert_hall_id INT FK, date DATE, performer VARCHAR)\n"
    ),
    "output_fields": {
        "query": "A single valid SQL SELECT statement",
        "tables_used": "list of table names",
    },
    "available_tools": ["sql_syntax_validator", "schema_checker"],
    "constraints": [
        "Use only tables: concert_hall, performance",
        "Must aggregate performance counts per hall",
        "Must return both name and capacity",
        "Return only the top-1 hall",
        "Output only the SQL query string",
    ],
    "success_criteria": (
        "Query produces correct result when run against test data. "
        "Must reference concert_hall and performance tables. "
        "Must use COUNT, GROUP BY concert_hall_id, ORDER BY or subquery for top-1."
    ),
    "noise_sensitive_fields": ["query", "tables_used"],
    "ground_truth_evaluator": "sql_execution",
    "reference_answer": {
        "name": "Royal Opera House",
        "capacity": 2256,
    },
    "test_data": {
        "concert_hall": [
            {"concert_hall_id": 1, "name": "Royal Opera House", "city": "London", "capacity": 2256},
            {"concert_hall_id": 2, "name": "Carnegie Hall",     "city": "NYC",    "capacity": 2804},
            {"concert_hall_id": 3, "name": "Sydney Opera",      "city": "Sydney", "capacity": 1547},
        ],
        "performance": [
            {"performance_id": 1,  "concert_hall_id": 1, "date": "2025-01-10", "performer": "A"},
            {"performance_id": 2,  "concert_hall_id": 1, "date": "2025-02-14", "performer": "B"},
            {"performance_id": 3,  "concert_hall_id": 1, "date": "2025-03-20", "performer": "C"},
            {"performance_id": 4,  "concert_hall_id": 2, "date": "2025-01-05", "performer": "D"},
            {"performance_id": 5,  "concert_hall_id": 2, "date": "2025-04-01", "performer": "E"},
            {"performance_id": 6,  "concert_hall_id": 3, "date": "2025-06-15", "performer": "F"},
        ],
    },
    "spider_metadata": {
        "source": "Spider benchmark (CC BY-SA 4.0)",
        "difficulty": "medium",
        "original_question": "What is the name and capacity of the concert hall that had the most performances?",
    },
}


SPIDER_STUDENT_ADVISOR: dict = {
    "name": "spider_student_advisor",
    "goal": (
        "Write a SQL query to answer: "
        "'How many students have an advisor whose department is different from the student\\'s major?'\n"
        "\n"
        "SCHEMA:\n"
        "  student(student_id INT PK, name VARCHAR, major VARCHAR, advisor_id INT FK)\n"
        "  advisor(advisor_id INT PK, name VARCHAR, department VARCHAR)\n"
    ),
    "output_fields": {
        "query": "A single valid SQL SELECT statement returning a single integer count",
        "tables_used": "list of table names",
    },
    "available_tools": ["sql_syntax_validator", "schema_checker"],
    "constraints": [
        "Use only tables: student, advisor",
        "JOIN on advisor_id",
        "Filter where major != department",
        "Return a single COUNT value",
    ],
    "success_criteria": (
        "Query returns the correct count (2) when run against test data. "
        "Must join student and advisor, filter mismatched major/department."
    ),
    "noise_sensitive_fields": ["query", "tables_used"],
    "ground_truth_evaluator": "sql_execution",
    "reference_answer": {"count": 2},
    "test_data": {
        "student": [
            {"student_id": 1, "name": "Alice", "major": "CS",   "advisor_id": 10},
            {"student_id": 2, "name": "Bob",   "major": "Math", "advisor_id": 11},
            {"student_id": 3, "name": "Carol", "major": "CS",   "advisor_id": 12},
            {"student_id": 4, "name": "Dave",  "major": "Bio",  "advisor_id": 10},
        ],
        "advisor": [
            {"advisor_id": 10, "name": "Dr. Smith", "department": "CS"},   # Alice: CS=CS ✓, Dave: Bio≠CS ✗
            {"advisor_id": 11, "name": "Dr. Jones", "department": "Math"}, # Bob: Math=Math ✓
            {"advisor_id": 12, "name": "Dr. Brown", "department": "EE"},   # Carol: CS≠EE ✗
        ],
    },
    "spider_metadata": {
        "source": "Spider benchmark (CC BY-SA 4.0)",
        "difficulty": "medium",
        "original_question": "How many students have advisors from a different department than their major?",
    },
}


# ── HumanEval samples ─────────────────────────────────────────────────────────
# Derived from HumanEval (MIT license), problems 0 and 26.
# Ground truth evaluated by running the embedded unit tests.

HUMANEVAL_HAS_CLOSE_ELEMENTS: dict = {
    "name": "humaneval_has_close_elements",
    "goal": (
        "Implement the Python function:\n"
        "\n"
        "def has_close_elements(numbers: list[float], threshold: float) -> bool:\n"
        "    \"\"\"Check if any two numbers in the list are closer to each other\n"
        "    than the given threshold.\n"
        "    >>> has_close_elements([1.0, 2.0, 3.0], 0.5) == False\n"
        "    >>> has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3) == True\n"
        "    \"\"\"\n"
    ),
    "output_fields": {
        "function_name": "has_close_elements",
        "signature": "def has_close_elements(numbers: list[float], threshold: float) -> bool:",
        "implementation": "complete function body",
    },
    "available_tools": ["python_syntax_checker", "unit_test_runner"],
    "constraints": [
        "Function name must be exactly `has_close_elements`",
        "Must accept exactly two parameters: numbers and threshold",
        "Must return a boolean",
        "O(n^2) brute-force is acceptable",
        "Do not import any external libraries",
    ],
    "success_criteria": (
        "Must pass these tests:\n"
        "  has_close_elements([1.0, 2.0, 3.0], 0.5) == False\n"
        "  has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3) == True\n"
        "  has_close_elements([1.0, 2.0, 3.0], 2.0) == True\n"
        "  has_close_elements([], 0.1) == False\n"
        "  has_close_elements([1.0], 0.1) == False\n"
        "  has_close_elements([1.0, 1.0], 0.0) == True"
    ),
    "noise_sensitive_fields": ["function_name", "signature", "implementation"],
    "ground_truth_evaluator": "python_unit_tests",
    "ground_truth_tests": [
        {"input": {"numbers": [1.0, 2.0, 3.0], "threshold": 0.5},             "expected": False},
        {"input": {"numbers": [1.0, 2.8, 3.0, 4.0, 5.0, 2.0], "threshold": 0.3}, "expected": True},
        {"input": {"numbers": [1.0, 2.0, 3.0], "threshold": 2.0},             "expected": True},
        {"input": {"numbers": [], "threshold": 0.1},                           "expected": False},
        {"input": {"numbers": [1.0], "threshold": 0.1},                       "expected": False},
        {"input": {"numbers": [1.0, 1.0], "threshold": 0.0},                  "expected": True},
    ],
    "humaneval_metadata": {
        "source": "HumanEval (MIT license)",
        "task_id": "HumanEval/0",
        "difficulty": "easy",
    },
}


HUMANEVAL_SORT_THIRD: dict = {
    "name": "humaneval_sort_third",
    "goal": (
        "Implement the Python function:\n"
        "\n"
        "def sort_third(l: list) -> list:\n"
        "    \"\"\"This function takes a list l and returns a list l' such that\n"
        "    l' is identical to l in indices not divisible by three, but its\n"
        "    values at indices divisible by three are sorted.\n"
        "    >>> sort_third([1, 2, 3]) == [1, 2, 3]\n"
        "    >>> sort_third([5, 6, 3, 4, 8, 9, 2]) == [2, 6, 3, 4, 8, 9, 5]\n"
        "    \"\"\"\n"
    ),
    "output_fields": {
        "function_name": "sort_third",
        "signature": "def sort_third(l: list) -> list:",
        "implementation": "complete function body",
    },
    "available_tools": ["python_syntax_checker", "unit_test_runner"],
    "constraints": [
        "Function name must be exactly `sort_third`",
        "Indices at positions 0, 3, 6, 9... must be sorted relative to each other",
        "All other indices must remain unchanged",
        "Do not import any external libraries",
    ],
    "success_criteria": (
        "Must pass:\n"
        "  sort_third([1, 2, 3]) == [1, 2, 3]\n"
        "  sort_third([5, 6, 3, 4, 8, 9, 2]) == [2, 6, 3, 4, 8, 9, 5]\n"
        "  sort_third([1, 2, 3, 5, 6, 3, 4, 8, 9, 2]) == [1, 2, 3, 5, 6, 3, 2, 8, 9, 4]\n"
        "  sort_third([]) == []\n"
        "  sort_third([1]) == [1]"
    ),
    "noise_sensitive_fields": ["function_name", "signature", "implementation"],
    "ground_truth_evaluator": "python_unit_tests",
    "ground_truth_tests": [
        {"input": {"l": [1, 2, 3]},                       "expected": [1, 2, 3]},
        {"input": {"l": [5, 6, 3, 4, 8, 9, 2]},           "expected": [2, 6, 3, 4, 8, 9, 5]},
        {"input": {"l": [1, 2, 3, 5, 6, 3, 4, 8, 9, 2]}, "expected": [1, 2, 3, 5, 6, 3, 2, 8, 9, 4]},
        {"input": {"l": []},                              "expected": []},
        {"input": {"l": [1]},                             "expected": [1]},
    ],
    "humaneval_metadata": {
        "source": "HumanEval (MIT license)",
        "task_id": "HumanEval/33",
        "difficulty": "medium",
    },
}


# ── ToolBench-style scenarios ─────────────────────────────────────────────────
# Inspired by ToolBench's real-world tool-use traces.
# Tests tool selection and argument formation under hallucination noise.

TOOLBENCH_WEATHER_PIPELINE: dict = {
    "name": "toolbench_weather_pipeline",
    "goal": (
        "Answer the question: 'Is it safe to schedule an outdoor event in London next Saturday? "
        "Give a recommendation with temperature, precipitation probability, and wind speed.'\n"
        "\n"
        "Use the available tools to:\n"
        "  1. get_coordinates(city='London') → {lat, lon}\n"
        "  2. get_weather_forecast(lat=<lat>, lon=<lon>, days=7) → list of daily forecasts\n"
        "  3. Format and return the recommendation for the Saturday entry\n"
    ),
    "output_fields": {
        "temperature_c":          "float — temperature in Celsius for Saturday",
        "precipitation_prob_pct": "integer — precipitation probability 0-100",
        "wind_speed_kmh":         "float — wind speed in km/h",
        "is_safe":                "boolean — true if precip_prob < 40 and wind < 30 km/h",
        "recommendation":         "string — one sentence explaining the recommendation",
        "tools_called":           "list of tool names actually invoked",
    },
    "available_tools": ["get_coordinates", "get_weather_forecast"],
    "constraints": [
        "Must call get_coordinates before get_weather_forecast",
        "Tool names must match exactly: 'get_coordinates', 'get_weather_forecast'",
        "is_safe must be true iff precipitation_prob_pct < 40 AND wind_speed_kmh < 30",
        "tools_called must contain both tool names in order",
        "Saturday is defined as day index 6 (0-indexed from today)",
    ],
    "success_criteria": (
        "Both tools called in correct order with correct arguments. "
        "is_safe correctly computed from precipitation and wind thresholds. "
        "tools_called lists both tools."
    ),
    "noise_sensitive_fields": ["tools_called", "is_safe", "precipitation_prob_pct"],
    "ground_truth_evaluator": "tool_call_sequence",
    "tool_mock_responses": {
        "get_coordinates": {"lat": 51.5074, "lon": -0.1278},
        "get_weather_forecast_saturday": {
            "date": "2026-04-18",
            "temperature_c": 14.2,
            "precipitation_prob_pct": 25,
            "wind_speed_kmh": 18.3,
        },
    },
    "reference_tool_sequence": ["get_coordinates", "get_weather_forecast"],
    "toolbench_metadata": {
        "source": "ToolBench-inspired (API tool-use benchmark)",
        "category": "weather_data",
        "difficulty": "medium",
    },
}


# ── Registry ──────────────────────────────────────────────────────────────────

DATASET_SCENARIOS: dict[str, dict] = {
    "spider_concert_hall":         SPIDER_CONCERT_HALL,
    "spider_student_advisor":      SPIDER_STUDENT_ADVISOR,
    "humaneval_has_close_elements": HUMANEVAL_HAS_CLOSE_ELEMENTS,
    "humaneval_sort_third":         HUMANEVAL_SORT_THIRD,
    "toolbench_weather_pipeline":   TOOLBENCH_WEATHER_PIPELINE,
}
