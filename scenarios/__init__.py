"""
scenarios/

Test scenarios derived from the paper's Appendix A and B session traces.
Each scenario is a task_spec dict consumed by both ACP and MCP sessions.
"""
from scenarios.scenario_a import PRODUCT_ORDER_TASK
from scenarios.scenario_b import USER_PROFILE_TASK
from scenarios.scenario_c import DATA_TRANSFORM_TASK

__all__ = ["PRODUCT_ORDER_TASK", "USER_PROFILE_TASK", "DATA_TRANSFORM_TASK"]
