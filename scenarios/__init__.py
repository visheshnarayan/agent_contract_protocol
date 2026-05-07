"""
scenarios/

Test scenarios for ACP vs MCP benchmarking.
All scenarios include a `ground_truth_evaluator` — a deterministic
callable (output: str) -> bool used as the canonical success oracle
for both ACP and MCP, eliminating protocol-asymmetric evaluation.

Original paper scenarios (Appendix A/B):
  product_order_json  — schema compliance + missing field recovery
  user_profile_fetch  — hallucinated tool name recovery
  data_transform      — multi-step computed field validation

Extended scenarios (additional failure modes):
  code_generation     — Python function with ground-truth unit tests
  sql_generation      — text-to-SQL with JOIN constraints
  api_composition     — 3-tool chain with step dependencies
  form_filling        — 14-field form with cross-field constraints

Dataset-grounded scenarios (deterministic pass/fail):
  spider_concert_hall          — Spider benchmark SQL
  spider_student_advisor       — Spider benchmark SQL (JOIN + filter)
  humaneval_has_close_elements — HumanEval code generation
  humaneval_sort_third         — HumanEval code generation
  toolbench_weather_pipeline   — ToolBench tool-use sequence

V2 scenarios (20 new, deterministic oracles, 4 categories):
  Infrastructure: invoice_generator, ci_build_status, health_check_response,
                  config_diff, access_control_rule
  Data Eng:       log_event_parser, metric_datapoint, csv_record_transform,
                  schema_migration_plan, data_quality_report
  API/Integration: rest_api_response, webhook_payload, rate_limit_response,
                   pagination_result, auth_token_response
  Business:       expense_claim, shipment_label, currency_conversion,
                  product_catalog_entry, meeting_record
"""
from scenarios.scenario_a import PRODUCT_ORDER_TASK
from scenarios.scenario_b import USER_PROFILE_TASK
from scenarios.scenario_c import DATA_TRANSFORM_TASK
from scenarios.scenario_d import CODE_GENERATION_TASK
from scenarios.scenario_e import SQL_GENERATION_TASK
from scenarios.scenario_f import API_COMPOSITION_TASK
from scenarios.scenario_g import FORM_FILLING_TASK
from scenarios.dataset_scenarios import (
    SPIDER_CONCERT_HALL,
    SPIDER_STUDENT_ADVISOR,
    HUMANEVAL_HAS_CLOSE_ELEMENTS,
    HUMANEVAL_SORT_THIRD,
    TOOLBENCH_WEATHER_PIPELINE,
    HUMANEVAL_FIB4,
    HUMANEVAL_DERIVATIVE,
    HUMANEVAL_CIRCULAR_SHIFT,
    SPIDER_EMPLOYEE_MANAGER,
    SPIDER_DEPARTMENT_BUDGET,
    SPIDER_PRODUCT_POPULARITY,
    DATASET_SCENARIOS,
)
from scenarios.scenarios_v2 import V2_SCENARIOS
from scenarios.adversarial_scenarios import ADVERSARIAL_SCENARIOS

# Canonical map used by run_tests.py and orchestrate.py
ALL_SCENARIOS: dict[str, dict] = {
    # Paper scenarios (now with deterministic ground_truth_evaluator)
    "product_order_json":          PRODUCT_ORDER_TASK,
    "user_profile_fetch":          USER_PROFILE_TASK,
    "data_transform":              DATA_TRANSFORM_TASK,
    # Extended scenarios
    "code_generation":             CODE_GENERATION_TASK,
    "sql_generation":              SQL_GENERATION_TASK,
    "api_composition":             API_COMPOSITION_TASK,
    "form_filling":                FORM_FILLING_TASK,
    # Dataset-grounded
    "spider_concert_hall":         SPIDER_CONCERT_HALL,
    "spider_student_advisor":      SPIDER_STUDENT_ADVISOR,
    "humaneval_has_close_elements": HUMANEVAL_HAS_CLOSE_ELEMENTS,
    "humaneval_sort_third":         HUMANEVAL_SORT_THIRD,
    "toolbench_weather_pipeline":   TOOLBENCH_WEATHER_PIPELINE,
    # Dataset-grounded (hard)
    "humaneval_fib4":               HUMANEVAL_FIB4,
    "humaneval_derivative":         HUMANEVAL_DERIVATIVE,
    "humaneval_circular_shift":     HUMANEVAL_CIRCULAR_SHIFT,
    "spider_employee_manager":      SPIDER_EMPLOYEE_MANAGER,
    "spider_department_budget":     SPIDER_DEPARTMENT_BUDGET,
    "spider_product_popularity":    SPIDER_PRODUCT_POPULARITY,
    # V2: 20 new scenarios with deterministic oracles
    **V2_SCENARIOS,
    # V7: adversarial scenarios (underspecified contracts + pure retrieval)
    **ADVERSARIAL_SCENARIOS,
}

__all__ = [
    "PRODUCT_ORDER_TASK", "USER_PROFILE_TASK", "DATA_TRANSFORM_TASK",
    "CODE_GENERATION_TASK", "SQL_GENERATION_TASK", "API_COMPOSITION_TASK",
    "FORM_FILLING_TASK",
    "SPIDER_CONCERT_HALL", "SPIDER_STUDENT_ADVISOR",
    "HUMANEVAL_HAS_CLOSE_ELEMENTS", "HUMANEVAL_SORT_THIRD",
    "TOOLBENCH_WEATHER_PIPELINE",
    "HUMANEVAL_FIB4", "HUMANEVAL_DERIVATIVE", "HUMANEVAL_CIRCULAR_SHIFT",
    "SPIDER_EMPLOYEE_MANAGER", "SPIDER_DEPARTMENT_BUDGET", "SPIDER_PRODUCT_POPULARITY",
    "DATASET_SCENARIOS",
    "V2_SCENARIOS",
    "ADVERSARIAL_SCENARIOS",
    "ALL_SCENARIOS",
]
