"""
scenarios/scenario_d.py

Code Generation scenario: Python function with a verifiable spec.

Tests ACP's ability to recover from:
  - Syntax errors in generated code
  - Missing required function signature elements
  - Off-by-one / semantic errors in logic

This scenario has a DETERMINISTIC success criterion: the generated function
must satisfy all three embedded unit tests (evaluated by the verifier as
string-based test execution). This makes it suitable for ground-truth
validation rather than LLM-judged pass/fail.

Stress points:
  - RespondingAgent must produce syntactically valid Python
  - Function signature must match spec exactly
  - All edge cases (empty list, negative values) must be handled
  - Noise that corrupts the function body → SYNTAX_ERROR recovery
"""

CODE_GENERATION_TASK: dict = {
    "name": "code_generation",
    "goal": (
        "Write a Python function `compute_order_stats(orders: list[dict]) -> dict` "
        "that computes summary statistics over a list of order records. "
        "Each order has keys: 'order_id' (str), 'amount' (float), 'status' (str: 'complete'|'pending'|'cancelled'). "
        "Return a dict with exactly these keys: "
        "'total_revenue' (sum of amount for complete orders), "
        "'pending_count' (number of pending orders), "
        "'cancellation_rate' (cancelled / total, float 0–1, rounded to 4 decimal places), "
        "'avg_order_value' (mean amount across ALL orders, 0.0 if empty list)."
    ),
    "output_fields": {
        "function_name": "compute_order_stats",
        "signature": "def compute_order_stats(orders: list[dict]) -> dict:",
        "total_revenue": "sum of amount where status == 'complete'",
        "pending_count": "count of orders where status == 'pending'",
        "cancellation_rate": "cancelled / total, rounded to 4 decimal places, 0.0 if total == 0",
        "avg_order_value": "mean of all amounts, 0.0 if orders is empty",
    },
    "available_tools": ["python_syntax_checker", "unit_test_runner"],
    "constraints": [
        "Function must be named exactly `compute_order_stats`",
        "Must accept a single argument `orders: list[dict]`",
        "Must return a dict with exactly the four keys listed",
        "Handle empty list: return {'total_revenue': 0.0, 'pending_count': 0, 'cancellation_rate': 0.0, 'avg_order_value': 0.0}",
        "cancellation_rate must be rounded to 4 decimal places using round()",
        "Do not import any external libraries — use only built-ins",
    ],
    "success_criteria": (
        "The function must pass these unit tests:\n"
        "  TEST 1 (basic): orders=[{'order_id':'1','amount':100.0,'status':'complete'},"
        "{'order_id':'2','amount':50.0,'status':'pending'},"
        "{'order_id':'3','amount':25.0,'status':'cancelled'}] "
        "→ total_revenue=100.0, pending_count=1, cancellation_rate=0.3333, avg_order_value=58.3333\n"
        "  TEST 2 (empty): compute_order_stats([]) → all zero values\n"
        "  TEST 3 (all_cancelled): all status='cancelled' "
        "→ total_revenue=0.0, cancellation_rate=1.0"
    ),
    "noise_sensitive_fields": ["function_name", "signature", "cancellation_rate"],
    "ground_truth_tests": [
        {
            "name": "basic",
            "input": [
                {"order_id": "1", "amount": 100.0, "status": "complete"},
                {"order_id": "2", "amount": 50.0,  "status": "pending"},
                {"order_id": "3", "amount": 25.0,  "status": "cancelled"},
            ],
            "expected": {
                "total_revenue": 100.0,
                "pending_count": 1,
                "cancellation_rate": 0.3333,
                "avg_order_value": 58.3333,
            },
        },
        {
            "name": "empty_list",
            "input": [],
            "expected": {
                "total_revenue": 0.0,
                "pending_count": 0,
                "cancellation_rate": 0.0,
                "avg_order_value": 0.0,
            },
        },
        {
            "name": "all_cancelled",
            "input": [
                {"order_id": "1", "amount": 10.0, "status": "cancelled"},
                {"order_id": "2", "amount": 20.0, "status": "cancelled"},
            ],
            "expected": {
                "total_revenue": 0.0,
                "pending_count": 0,
                "cancellation_rate": 1.0,
                "avg_order_value": 15.0,
            },
        },
    ],
}
