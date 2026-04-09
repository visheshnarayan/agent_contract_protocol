"""
scenarios/scenario_c.py

Scenario C: Multi-step Data Transformation.

A more complex scenario that requires:
  - Multiple sequential reasoning steps
  - Schema-constrained output with nested fields
  - Type validation (integer vs string vs array)
  - Semantic validation (computed fields must be mathematically consistent)

This scenario stresses the VERIFYING phase most heavily, as the
RequestingAgent must check not just presence but semantic correctness.
"""

DATA_TRANSFORM_TASK: dict = {
    "name": "data_transform",
    "goal": (
        "Transform a raw sales record into a normalized analytics event, "
        "computing derived fields (total_value, discount_applied, tax_amount) "
        "and categorizing the transaction."
    ),
    "output_fields": {
        "event_id": "string (UUID format)",
        "transaction_type": "string ('purchase', 'refund', or 'void')",
        "items": "array of objects with keys: sku, quantity, unit_price",
        "subtotal": "float",
        "discount_applied": "float (0.0 if none)",
        "tax_amount": "float",
        "total_value": "float (subtotal - discount + tax)",
        "currency": "string (ISO 4217, e.g. 'USD')",
        "processed_at": "ISO 8601 datetime string",
        "metadata": "object with keys: source, version",
    },
    "available_tools": ["compute_tax", "generate_uuid", "validate_schema"],
    "constraints": [
        "event_id must be a valid UUID (use generate_uuid tool)",
        "total_value = subtotal - discount_applied + tax_amount",
        "tax_amount computed via compute_tax tool (rate: 8.5%)",
        "currency must be a valid ISO 4217 code",
        "items array must have at least 1 element",
        "Each item must have sku (string), quantity (int > 0), unit_price (float)",
        "subtotal = sum of (quantity * unit_price) for all items",
    ],
    "noise_sensitive_fields": ["total_value", "tax_amount", "items", "event_id"],
}
