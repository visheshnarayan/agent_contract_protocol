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
}
