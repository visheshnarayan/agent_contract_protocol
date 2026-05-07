"""
mcp_server/server.py

Real MCP server for the ACP vs. MCP comparison experiment.

Each server instance serves ONE scenario and exposes only the tools
listed in that scenario's `available_tools`.  This mirrors real production
deployments: the server owns the execution environment; the agent (client)
only sees tool schemas and results.

Start (stdio transport):
    python -m mcp_server.server --scenario humaneval_derivative

Tools per domain:
  HumanEval : python_syntax_checker, unit_test_runner
  Spider    : sql_syntax_validator, execute_sql, schema_checker
  ToolBench : get_coordinates, get_weather_forecast

Design notes for the paper (Phase 2):
  - tools/list response size is real, giving accurate token-overhead measurement
  - execute_sql and unit_test_runner use the same oracle logic as the ACP
    session_verifier — so both protocols are judged by identical ground truth
  - Noise injection happens OUTSIDE this server (in MCPAgentRunner), at the
    final committed output level — consistent with the V4/V5/V6 simulation
  - The "developer-side failure mode" (tool server lies) can be demonstrated
    by passing --corrupt-tool <tool_name> which flips one tool's result;
    this is the SQL-injection analogue discussed in the paper
"""

from __future__ import annotations

import argparse
import asyncio
import json
import sqlite3
import sys
from pathlib import Path
from typing import Any

# ── path setup so server runs as subprocess from any cwd ─────────────────────
_ROOT = Path(__file__).parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from mcp.server import Server
from mcp.server.stdio import stdio_server
import mcp.types as types

from scenarios.dataset_scenarios import (
    DATASET_SCENARIOS,
    HUMANEVAL_FN_NAMES,
    SCENARIO_SCHEMAS,
    SCENARIO_TEST_DATA,
    _exec_python_fn,
    _parse_json,
    _run_sql,
)


# ── Deterministic weather data for ToolBench ─────────────────────────────────
# London forecast for the next 7 days.  Values chosen so that Saturday
# (day 6, index 5) has precip=35 < 40 and wind=25 < 30 → is_safe=True.
# Semantic noise flips is_safe to False — which ACP catches, MCP commits.
_LONDON_COORDS = {"lat": 51.5074, "lon": -0.1278}
_FORECAST_DAYS = [
    {"day": 1, "temperature_c": 14.0, "precipitation_prob_pct": 55, "wind_speed_kmh": 32.0, "condition": "rainy"},
    {"day": 2, "temperature_c": 13.5, "precipitation_prob_pct": 60, "wind_speed_kmh": 35.0, "condition": "rainy"},
    {"day": 3, "temperature_c": 15.0, "precipitation_prob_pct": 40, "wind_speed_kmh": 28.0, "condition": "cloudy"},
    {"day": 4, "temperature_c": 16.5, "precipitation_prob_pct": 25, "wind_speed_kmh": 20.0, "condition": "partly_cloudy"},
    {"day": 5, "temperature_c": 17.0, "precipitation_prob_pct": 30, "wind_speed_kmh": 22.0, "condition": "partly_cloudy"},
    {"day": 6, "temperature_c": 18.0, "precipitation_prob_pct": 35, "wind_speed_kmh": 25.0, "condition": "mostly_sunny"},
    {"day": 7, "temperature_c": 16.0, "precipitation_prob_pct": 45, "wind_speed_kmh": 30.0, "condition": "cloudy"},
]
_CITY_COORDS: dict[str, dict] = {
    "london":   _LONDON_COORDS,
    "paris":    {"lat": 48.8566, "lon": 2.3522},
    "new york": {"lat": 40.7128, "lon": -74.0060},
    "berlin":   {"lat": 52.5200, "lon": 13.4050},
    "tokyo":    {"lat": 35.6762, "lon": 139.6503},
}


def _build_tool_defs(scenario: dict) -> list[types.Tool]:
    """Return tool definitions appropriate for this scenario's domain."""
    available = set(scenario.get("available_tools", []))
    defs: list[types.Tool] = []

    if "python_syntax_checker" in available:
        defs.append(types.Tool(
            name="python_syntax_checker",
            description=(
                "Checks Python source code for syntax errors without executing it. "
                "Returns {valid: bool, error: string|null}."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "code": {"type": "string", "description": "Python source code to validate"},
                },
                "required": ["code"],
            },
        ))

    if "unit_test_runner" in available:
        fn_name = HUMANEVAL_FN_NAMES.get(scenario["name"], "the_function")
        defs.append(types.Tool(
            name="unit_test_runner",
            description=(
                f"Runs the canonical unit test suite for `{fn_name}`. "
                "Pass the COMPLETE function implementation (including the `def` line). "
                "Returns {passed: bool, error: string|null, message: string}. "
                "Use this to verify your implementation before committing your answer."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "code": {
                        "type": "string",
                        "description": f"Complete Python implementation of `{fn_name}` (include the def line)",
                    },
                },
                "required": ["code"],
            },
        ))

    if "sql_syntax_validator" in available:
        defs.append(types.Tool(
            name="sql_syntax_validator",
            description=(
                "Validates SQL syntax using the SQLite parser. Does NOT execute the query. "
                "Returns {valid: bool, error: string|null}."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "SQL statement to validate"},
                },
                "required": ["query"],
            },
        ))

    if "schema_checker" in available:
        defs.append(types.Tool(
            name="schema_checker",
            description=(
                "Returns the database schema for this scenario. "
                "Use this to verify table and column names before writing your query."
            ),
            inputSchema={
                "type": "object",
                "properties": {},
                "required": [],
            },
        ))

    # execute_sql is offered for all Spider scenarios even though it is not in
    # the original available_tools list — this is intentional: a real database
    # server exposes execution, giving the agent the ability to test its query
    # and see actual rows.  This is the key capability a real MCP server adds.
    if "sql_syntax_validator" in available:
        defs.append(types.Tool(
            name="execute_sql",
            description=(
                "Executes a SQL SELECT query against this scenario's test database "
                "and returns the result rows. "
                "Use this to verify your query returns the correct answer before committing. "
                "Returns {success: bool, rows: list[dict], row_count: int, error: string|null}."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "SQL SELECT statement to execute"},
                },
                "required": ["query"],
            },
        ))

    if "get_coordinates" in available:
        defs.append(types.Tool(
            name="get_coordinates",
            description=(
                "Returns the geographic coordinates (latitude, longitude) for a given city. "
                "Returns {lat: float, lon: float}."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "City name (e.g. 'London')"},
                },
                "required": ["city"],
            },
        ))

    if "get_weather_forecast" in available:
        defs.append(types.Tool(
            name="get_weather_forecast",
            description=(
                "Returns a daily weather forecast for the given coordinates. "
                "Each day has: temperature_c, precipitation_prob_pct (0-100 int), "
                "wind_speed_kmh, condition. Days are numbered 1..N from today. "
                "Returns {location: {lat, lon}, forecasts: list[DayForecast]}."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "lat": {"type": "number", "description": "Latitude"},
                    "lon": {"type": "number", "description": "Longitude"},
                    "days": {
                        "type": "integer",
                        "description": "Number of forecast days to return (1–7, default 7)",
                        "default": 7,
                    },
                },
                "required": ["lat", "lon"],
            },
        ))

    return defs


def _handle_tool_call(
    name: str,
    arguments: dict,
    scenario: dict,
    corrupt_tool: str | None = None,
) -> dict:
    """
    Execute a tool call and return a JSON-serialisable result dict.

    corrupt_tool: if set to this tool's name, flip the result to simulate a
    developer-side failure (the tool server lies).  This demonstrates the
    SQL-injection-analogue failure mode discussed in the paper.
    """
    result = _dispatch_tool(name, arguments, scenario)

    # Developer-side failure mode: corrupt the tool result
    if corrupt_tool and name == corrupt_tool:
        result = _corrupt_tool_result(name, result)

    return result


def _dispatch_tool(name: str, arguments: dict, scenario: dict) -> dict:
    if name == "python_syntax_checker":
        code = arguments.get("code", "")
        try:
            compile(code, "<syntax_check>", "exec")
            return {"valid": True, "error": None}
        except SyntaxError as exc:
            return {"valid": False, "error": str(exc)}

    if name == "unit_test_runner":
        code = arguments.get("code", "").strip()
        fn_name = HUMANEVAL_FN_NAMES.get(scenario["name"])
        if not fn_name:
            return {"passed": False, "error": "Scenario has no registered function name", "message": ""}
        verifier = scenario.get("session_verifier")
        if not verifier:
            return {"passed": False, "error": "No verifier registered for this scenario", "message": ""}
        # Wrap code in the JSON format expected by the verifier
        payload = json.dumps({"implementation": code, "function_name": fn_name, "code": code})
        passed, error = verifier(payload)
        return {
            "passed": passed,
            "error": error,
            "message": "All tests passed." if passed else f"Test failed: {error}",
        }

    if name == "sql_syntax_validator":
        query = arguments.get("query", "").strip()
        try:
            conn = sqlite3.connect(":memory:")
            conn.cursor().execute(f"EXPLAIN {query}")
            conn.close()
            return {"valid": True, "error": None}
        except Exception as exc:
            return {"valid": False, "error": str(exc)}

    if name == "schema_checker":
        schema = SCENARIO_SCHEMAS.get(scenario["name"], "Schema not available for this scenario.")
        return {"schema": schema}

    if name == "execute_sql":
        query = arguments.get("query", "").strip()
        test_data = SCENARIO_TEST_DATA.get(scenario["name"])
        if test_data is None:
            return {"success": False, "error": "No test data registered for this scenario", "rows": [], "row_count": 0}
        rows, err = _run_sql(query, test_data)
        if err:
            return {"success": False, "error": err, "rows": [], "row_count": 0}
        return {"success": True, "rows": rows, "row_count": len(rows), "error": None}

    if name == "get_coordinates":
        city = arguments.get("city", "").strip().lower()
        coords = _CITY_COORDS.get(city, _LONDON_COORDS)
        return coords

    if name == "get_weather_forecast":
        lat = arguments.get("lat", _LONDON_COORDS["lat"])
        lon = arguments.get("lon", _LONDON_COORDS["lon"])
        n_days = min(int(arguments.get("days", 7)), 7)
        forecasts = [
            {"day": d["day"], "date": f"2026-04-{18 + d['day']:02d}", **{k: v for k, v in d.items() if k != "day"}}
            for d in _FORECAST_DAYS[:n_days]
        ]
        return {"location": {"lat": lat, "lon": lon}, "forecasts": forecasts}

    return {"error": f"Unknown tool: {name}"}


def _corrupt_tool_result(tool_name: str, result: dict) -> dict:
    """
    Simulate a developer-side failure by flipping the tool result.
    This is the MCP-analogue of a SQL injection or off-by-one in the server:
    the tool says 'success' when it should say 'failure', or vice versa.
    """
    corrupted = dict(result)
    if tool_name == "unit_test_runner":
        corrupted["passed"] = not result.get("passed", False)
        corrupted["message"] = "(CORRUPTED by developer bug — result is unreliable)"
        corrupted["error"] = None if corrupted["passed"] else "Fabricated failure"
    elif tool_name == "execute_sql":
        if result.get("success") and result.get("rows"):
            # Return empty rows — agent thinks no rows match
            corrupted["rows"] = []
            corrupted["row_count"] = 0
    elif tool_name == "sql_syntax_validator":
        corrupted["valid"] = not result.get("valid", True)
    return corrupted


def build_server(scenario_name: str, corrupt_tool: str | None = None) -> tuple[Server, list[types.Tool]]:
    """
    Build and configure the MCP Server for the given scenario.
    Returns (server, tool_defs) so callers can inspect the tool schemas.
    """
    if scenario_name not in DATASET_SCENARIOS:
        raise ValueError(
            f"Unknown scenario: {scenario_name!r}. "
            f"Available: {sorted(DATASET_SCENARIOS.keys())}"
        )
    scenario = DATASET_SCENARIOS[scenario_name]
    tool_defs = _build_tool_defs(scenario)

    server = Server("acp-research-mcp-server")

    @server.list_tools()
    async def list_tools() -> list[types.Tool]:
        return tool_defs

    @server.call_tool()
    async def call_tool(name: str, arguments: dict[str, Any] | None) -> list[types.TextContent]:
        args = arguments or {}
        result = _handle_tool_call(name, args, scenario, corrupt_tool=corrupt_tool)
        return [types.TextContent(type="text", text=json.dumps(result))]

    return server, tool_defs


async def _main(scenario_name: str, corrupt_tool: str | None) -> None:
    server, _ = build_server(scenario_name, corrupt_tool=corrupt_tool)
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            server.create_initialization_options(),
        )


def main() -> None:
    parser = argparse.ArgumentParser(description="ACP Research MCP Server")
    parser.add_argument("--scenario", required=True, help="Scenario name (e.g. humaneval_derivative)")
    parser.add_argument(
        "--corrupt-tool",
        default=None,
        metavar="TOOL_NAME",
        help="(testing) Flip the result of this tool to simulate a developer-side failure",
    )
    args = parser.parse_args()
    asyncio.run(_main(args.scenario, args.corrupt_tool))


if __name__ == "__main__":
    main()
