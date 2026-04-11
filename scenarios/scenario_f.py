"""
scenarios/scenario_f.py

Multi-tool API composition scenario: 3-step tool chain where each step
depends on the prior step's output.

Tests ACP's recovery from:
  - Calling tools out of order (SEMANTIC_ERROR)
  - Wrong tool name (HALLUCINATED_TOOL)
  - Missing required field in intermediate result (MISSING_FIELD)
  - Broken chain: step 2 can't run because step 1 output was corrupted

This is the hardest scenario class — multi-step dependency means a single
noise corruption in step 1 can cascade and invalidate all downstream steps.
ACP's ErrorObject + contract revision must identify WHICH step failed and
correct only that step, preserving the others.

Stress points:
  - Three sequential tools: enrich_customer → apply_discount → generate_invoice
  - Each step has a required input from the prior step's output
  - Noise targets: tool names, intermediate field names, chaining logic
"""

API_COMPOSITION_TASK: dict = {
    "name": "api_composition",
    "goal": (
        "Execute a 3-step customer invoice pipeline using the available tools:\n"
        "\n"
        "STEP 1: Call `enrich_customer(customer_id='CUST-001')` to get customer data.\n"
        "  → Returns: {name, email, tier: 'gold'|'silver'|'bronze', account_age_days}\n"
        "\n"
        "STEP 2: Call `apply_discount(tier=<from step 1>, base_amount=450.00)` to compute\n"
        "  the discounted price.\n"
        "  → Returns: {discount_pct, final_amount, discount_code}\n"
        "\n"
        "STEP 3: Call `generate_invoice(customer_name=<from step 1>, amount=<final_amount from step 2>,\n"
        "  discount_code=<from step 2>, line_items=[{'description':'Pro Plan','quantity':1,'unit_price':450.00}])\n"
        "  → Returns: {invoice_id, pdf_url, due_date}\n"
        "\n"
        "Assemble the final output combining results from all three steps."
    ),
    "output_fields": {
        "customer_name":  "string (from enrich_customer)",
        "customer_tier":  "string: 'gold'|'silver'|'bronze' (from enrich_customer)",
        "discount_pct":   "float (from apply_discount)",
        "final_amount":   "float (from apply_discount)",
        "discount_code":  "string (from apply_discount)",
        "invoice_id":     "string (from generate_invoice)",
        "pdf_url":        "string (from generate_invoice)",
        "due_date":       "ISO 8601 date string (from generate_invoice)",
        "steps_completed": "integer: must be 3",
    },
    "available_tools": [
        "enrich_customer",
        "apply_discount",
        "generate_invoice",
    ],
    "constraints": [
        "Must call tools in order: enrich_customer → apply_discount → generate_invoice",
        "Each tool call must use outputs from the previous step — no hardcoded values",
        "Tool names must match exactly: 'enrich_customer', 'apply_discount', 'generate_invoice'",
        "steps_completed must equal 3 in the final output",
        "final_amount in output must match the value returned by apply_discount",
        "customer_id for enrich_customer is always 'CUST-001'",
        "base_amount for apply_discount is always 450.00",
    ],
    "success_criteria": (
        "All three tools called in correct order with correct arguments. "
        "Final output contains all 9 required fields. "
        "Field values are consistent: customer_name matches enrich_customer output, "
        "final_amount matches apply_discount output, steps_completed == 3."
    ),
    "noise_sensitive_fields": ["customer_tier", "discount_code", "invoice_id", "steps_completed"],
    "tool_mock_responses": {
        "enrich_customer": {
            "name": "Morgan Chen",
            "email": "m.chen@example.com",
            "tier": "gold",
            "account_age_days": 847,
        },
        "apply_discount": {
            "discount_pct": 15.0,
            "final_amount": 382.50,
            "discount_code": "GOLD-2026-Q1",
        },
        "generate_invoice": {
            "invoice_id": "INV-2026-04-001",
            "pdf_url": "https://invoices.example.com/INV-2026-04-001.pdf",
            "due_date": "2026-05-10",
        },
    },
}
