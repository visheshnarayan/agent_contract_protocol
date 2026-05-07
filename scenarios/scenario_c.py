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

import json as _json
import re as _re


def _evaluate_data_transform(output: str) -> bool:
    """Deterministic oracle for data_transform."""
    try:
        data = _json.loads(output.strip())
    except Exception:
        return False
    required = ["event_id", "transaction_type", "items", "subtotal",
                "discount_applied", "tax_amount", "total_value",
                "currency", "processed_at", "metadata"]
    if not all(k in data for k in required):
        return False
    # UUID format
    if not _re.match(
        r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$",
        str(data["event_id"]), _re.IGNORECASE
    ):
        return False
    if data["transaction_type"] not in ("purchase", "refund", "void"):
        return False
    # Items array
    items = data.get("items", [])
    if not isinstance(items, list) or len(items) == 0:
        return False
    for item in items:
        if not all(k in item for k in ["sku", "quantity", "unit_price"]):
            return False
        if not isinstance(item["quantity"], int) or item["quantity"] <= 0:
            return False
    # Math: total_value = subtotal - discount + tax  (±0.02 tolerance for floats)
    subtotal  = float(data.get("subtotal", 0))
    discount  = float(data.get("discount_applied", 0))
    tax       = float(data.get("tax_amount", 0))
    total     = float(data.get("total_value", 0))
    if abs(total - (subtotal - discount + tax)) > 0.02:
        return False
    # Computed subtotal must match items (±0.02)
    computed_sub = sum(float(i["quantity"]) * float(i["unit_price"]) for i in items)
    if abs(subtotal - computed_sub) > 0.02:
        return False
    return True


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
    "ground_truth_evaluator": _evaluate_data_transform,
}
