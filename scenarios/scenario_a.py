"""
scenarios/scenario_a.py

Appendix A scenario: Product Order JSON generation.

From the paper:
  Session Trace: 2e2fca85 (Product Order JSON)

  PHASE 1: NEGOTIATION
    Recipient proposed: "Create JSON representing product order."
    Caller REJECTED — too vague; missing implementation details.
    Contract Updated → Rev 2 (requires JS code snippet + validation logic)
    Recipient re-proposed with Lodash stringify + validateAndSanitizeInput
    Caller APPROVED.

  PHASE 2: EXECUTION & FAULT RECOVERY
    Recipient Attempt 1: {"product_id": "abc-123"}  (missing required fields)
    Caller UPDATE — Missing mandatory fields quantity and price_usd
    Contract Updated → Rev 3 (explicitly defines data types for missing fields)
    Recipient Attempt 2: Full schema coverage
    Caller COMMIT

This scenario tests:
  - Semantic rejection during negotiation (plan too vague)
  - Missing-field injection during execution
  - Self-correction across contract revisions
"""

import json as _json
import re as _re


def _evaluate_product_order(output: str) -> bool:
    """Deterministic oracle for product_order_json."""
    try:
        data = _json.loads(output.strip())
    except Exception:
        return False
    required = ["product_id", "quantity", "price_usd", "customer_name",
                "order_timestamp", "validation_status"]
    if not all(k in data for k in required):
        return False
    if not isinstance(data["quantity"], int) or data["quantity"] <= 0:
        return False
    if not isinstance(data["price_usd"], (int, float)) or data["price_usd"] < 0:
        return False
    if data["validation_status"] not in ("valid", "invalid"):
        return False
    if not _re.match(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}", str(data["order_timestamp"])):
        return False
    return True


PRODUCT_ORDER_TASK: dict = {
    "name": "product_order_json",
    "goal": (
        "Generate a valid product order JSON object with all required fields, "
        "including validation logic for data types and error handling."
    ),
    "output_fields": {
        "product_id": "string (format: 'abc-123')",
        "quantity": "integer (must be > 0)",
        "price_usd": "float (two decimal places)",
        "customer_name": "string",
        "order_timestamp": "ISO 8601 datetime string",
        "validation_status": "string ('valid' or 'invalid')",
    },
    "available_tools": ["json_validator", "schema_enforcer"],
    "constraints": [
        "All fields must be present and non-null",
        "quantity must be a positive integer",
        "price_usd must have at most 2 decimal places",
        "order_timestamp must be a valid ISO 8601 string",
        "Include validation_status field indicating schema correctness",
    ],
    "noise_sensitive_fields": ["quantity", "price_usd", "order_timestamp"],
    "ground_truth_evaluator": _evaluate_product_order,
}
