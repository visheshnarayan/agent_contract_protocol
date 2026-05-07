"""
mcp_server/ccs_server.py

The Central Contract Store (CCS) exposed as an MCP server.

This is the key architectural demonstration for the paper:
  ACP is NOT a replacement for MCP — it is a session layer built ON TOP of it.
  The CCS itself is MCP-accessible, so any authorized MCP client (Claude Desktop,
  Claude Code, a monitoring dashboard) can inspect live session state, contract
  history, error logs, and audit trails without implementing the ACP protocol.

From the meeting notes:
  "contract store can be accessed with mcp, acp can be overkill but we want to
   show acp is built upon these current frameworks"

Start (stdio):
    python -m mcp_server.ccs_server               # demo mode (synthetic session)
    python -m mcp_server.ccs_server --session-file sessions.json  # load saved state

Tools exposed:
    list_active_sessions()       → {sessions: [...]}
    get_session_state(id)        → {session_id, state, task_name, retry_count, ...}
    get_contract(id)             → {task_description, output_schema, success_criteria, ...}
    get_error_log(id)            → {session_id, errors: [...]}
    get_audit_trail(id)          → {session_id, events: [...]}
    get_session_summary(id)      → full structured summary (for dashboards/paper appendix)

Paper: these tool schemas, as returned by tools/list, form Appendix B of the paper
(CCS MCP API Schema).  The tools/list response is also the evidence that ACP's state
layer is transparent and auditable by any MCP client.
"""

from __future__ import annotations

import argparse
import asyncio
import dataclasses
import json
import sys
import time
from pathlib import Path
from typing import Any

_ROOT = Path(__file__).parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from mcp.server import Server
from mcp.server.stdio import stdio_server
import mcp.types as types

from acp.ccs import CentralContractStore, SessionRecord
from acp.primitives import (
    AgentRole,
    AuditEntry,
    Contract,
    ErrorCode,
    ErrorObject,
    SessionState,
    TerminationReason,
)


# ── Serialisation helpers ────────────────────────────────────────────────────

def _contract_to_dict(c: Contract) -> dict:
    return {
        "task_description": c.task_description,
        "output_schema": c.output_schema,
        "success_criteria": c.success_criteria,
        "available_tools": c.available_tools,
        "constraints": c.constraints,
        "revision": c.revision,
        "parent_revision": c.parent_revision,
    }


def _error_to_dict(e: ErrorObject) -> dict:
    return {
        "error_code": e.error_code.value,
        "description": e.description,
        "correction_hint": e.correction_hint,
        "offending_field": e.offending_field,
        "expected": e.expected,
        "received": str(e.received)[:200] if e.received is not None else None,
        "timestamp": e.timestamp,
    }


def _audit_to_dict(a: AuditEntry) -> dict:
    return {
        "timestamp": a.timestamp,
        "event": a.event,
        "state_before": a.state_before.value,
        "state_after": a.state_after.value,
        "detail": a.detail,
    }


def _session_state_dict(rec: SessionRecord) -> dict:
    return {
        "session_id": rec.session_id,
        "task_name": rec.task_name,
        "state": rec.state.value,
        "retry_count": rec.retry_count,
        "negotiation_rounds": rec.negotiation_rounds,
        "error_count": len(rec.error_log),
        "revision_count": len(rec.revisions),
        "created_at": rec.created_at,
        "committed_at": rec.committed_at,
        "aborted_at": rec.aborted_at,
        "termination_reason": rec.termination_reason.value if rec.termination_reason else None,
    }


# ── Demo session factory ─────────────────────────────────────────────────────
# Pre-populates the CCS with a realistic spider_department_budget session that:
#   1. Negotiated a contract (2 rounds)
#   2. Executed and received a SEMANTIC_ERROR (HAVING→WHERE confusion)
#   3. Corrected via ErrorObject and committed successfully
# This gives the tools something interesting to show in the paper's appendix.

def _populate_demo_session(ccs: CentralContractStore) -> str:
    """Return the demo session_id after populating the CCS."""
    sid = ccs.create_session("spider_department_budget")

    # Contract negotiation
    ccs.update_state(sid, SessionState.NEGOTIATING, "HELLO received")
    contract = Contract(
        task_description=(
            "Write a SQL query: 'Which department names have a total salary budget "
            "exceeding 150000?' Tables: department(dept_id, name), employee(emp_id, dept_id, salary)"
        ),
        output_schema={"query": "string — SQL SELECT statement", "tables_used": "array of strings"},
        success_criteria=(
            "Query executes without error against test DB; returns exactly ['Engineering'] "
            "(total salary 190000 > 150000); Marketing (115000) and Sales (85000) excluded."
        ),
        available_tools=["sql_syntax_validator", "schema_checker"],
        constraints=[
            "JOIN department and employee on dept_id",
            "GROUP BY department",
            "Use HAVING SUM(salary) > 150000",
            "Return department name",
        ],
        revision=1,
        parent_revision=None,
    )
    ccs.set_contract(sid, contract, reason="initial proposal", issued_by=AgentRole.REQUESTING)
    ccs.increment_negotiation(sid)

    ccs.update_state(sid, SessionState.AGREED, "Interpretation approved")

    # First execution attempt — semantic error (WHERE instead of HAVING)
    ccs.update_state(sid, SessionState.EXECUTING, "BEGIN_TASK")
    ccs.update_state(sid, SessionState.VERIFYING, "Output received")

    wrong_output = json.dumps({
        "query": "SELECT d.name FROM department d JOIN employee e ON d.dept_id=e.dept_id WHERE SUM(e.salary) > 150000 GROUP BY d.dept_id, d.name",
        "tables_used": ["department", "employee"],
    })

    error = ErrorObject(
        error_code=ErrorCode.SEMANTIC_ERROR,
        description=(
            "SQL execution error: misuse of aggregate function SUM(). "
            "The query uses WHERE SUM(e.salary) > 150000 but WHERE cannot filter on aggregate functions. "
            "Use HAVING SUM(e.salary) > 150000 instead."
        ),
        correction_hint=(
            "Replace WHERE with HAVING for post-aggregation filters. "
            "Correct pattern: GROUP BY d.dept_id, d.name HAVING SUM(e.salary) > 150000"
        ),
        session_id=sid,
        offending_field="query",
        expected="HAVING SUM(e.salary) > 150000",
        received="WHERE SUM(e.salary) > 150000",
        timestamp=time.time(),
    )
    ccs.log_error(sid, error)
    ccs.increment_retry(sid)
    ccs.update_state(sid, SessionState.EXECUTING, "ErrorObject issued — retry 1")

    # Second execution — correct
    ccs.update_state(sid, SessionState.VERIFYING, "Corrected output received")
    ccs.commit(sid)

    return sid


# ── Server builder ────────────────────────────────────────────────────────────

def build_ccs_server(ccs: CentralContractStore) -> Server:
    """Configure and return the MCP server wrapping the given CCS instance."""

    server = Server("acp-ccs-server")

    tool_defs = [
        types.Tool(
            name="list_active_sessions",
            description=(
                "List all active ACP session IDs currently managed by the CCS. "
                "Active sessions are those not yet in a terminal state (COMMITTED or ABORTED)."
            ),
            inputSchema={"type": "object", "properties": {}, "required": []},
        ),
        types.Tool(
            name="get_session_state",
            description=(
                "Return the current FSM state and metadata for an ACP session: "
                "state, task_name, retry_count, negotiation_rounds, error_count, timestamps. "
                "The state is one of: INIT, NEGOTIATING, AGREED, EXECUTING, HOLD, "
                "VERIFYING, COMMITTED, ABORTED."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "session_id": {"type": "string", "description": "ACP session identifier"},
                },
                "required": ["session_id"],
            },
        ),
        types.Tool(
            name="get_contract",
            description=(
                "Return the active contract for an ACP session: task_description, "
                "output_schema, success_criteria, available_tools, constraints, and revision number. "
                "The contract is the mutual agreement that binds both agents — "
                "the responding agent cannot deviate from it without issuing a revision."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "session_id": {"type": "string", "description": "ACP session identifier"},
                },
                "required": ["session_id"],
            },
        ),
        types.Tool(
            name="get_error_log",
            description=(
                "Return all ErrorObjects issued during an ACP session. "
                "Each ErrorObject includes: error_code, description (the exact execution failure), "
                "correction_hint (what the agent must do next), offending_field, expected, received. "
                "These structured errors are what enable ACP's self-correction loop. "
                "MCP has no equivalent — its retries carry no structured failure information."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "session_id": {"type": "string", "description": "ACP session identifier"},
                },
                "required": ["session_id"],
            },
        ),
        types.Tool(
            name="get_audit_trail",
            description=(
                "Return the immutable audit trail for an ACP session: "
                "every FSM state transition and protocol event, in order, with timestamps. "
                "This is the forensic record of the entire session lifecycle. "
                "In production, this would be the tamper-evident log that compliance tools inspect."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "session_id": {"type": "string", "description": "ACP session identifier"},
                },
                "required": ["session_id"],
            },
        ),
        types.Tool(
            name="get_session_summary",
            description=(
                "Return a complete structured summary of an ACP session: "
                "state, contract, all errors, and audit trail in a single response. "
                "Useful for dashboards, post-mortem analysis, and paper appendix figures."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "session_id": {"type": "string", "description": "ACP session identifier"},
                },
                "required": ["session_id"],
            },
        ),
    ]

    @server.list_tools()
    async def list_tools() -> list[types.Tool]:
        return tool_defs

    @server.call_tool()
    async def call_tool(name: str, arguments: dict[str, Any] | None) -> list[types.TextContent]:
        args = arguments or {}
        result = _dispatch(name, args, ccs)
        return [types.TextContent(type="text", text=json.dumps(result, indent=2))]

    return server


def _dispatch(name: str, args: dict, ccs: CentralContractStore) -> dict:
    if name == "list_active_sessions":
        active = ccs.active_sessions()
        all_sessions = [s.session_id for s in ccs.all_sessions()]
        return {
            "active_sessions": active,
            "all_sessions": all_sessions,
            "total_count": ccs.session_count(),
        }

    session_id = args.get("session_id", "")
    try:
        rec = ccs.get(session_id)
    except KeyError:
        return {"error": f"Session '{session_id}' not found", "available": ccs.active_sessions()}

    if name == "get_session_state":
        return _session_state_dict(rec)

    if name == "get_contract":
        if rec.current_contract is None:
            return {"error": "No contract set yet for this session", "state": rec.state.value}
        result = _contract_to_dict(rec.current_contract)
        result["revision_history"] = [
            {
                "revision": r.revision_number,
                "reason": r.reason,
                "issued_by": r.issued_by.value,
            }
            for r in rec.revisions
        ]
        return result

    if name == "get_error_log":
        return {
            "session_id": session_id,
            "error_count": len(rec.error_log),
            "errors": [_error_to_dict(e) for e in rec.error_log],
        }

    if name == "get_audit_trail":
        return {
            "session_id": session_id,
            "event_count": len(rec.audit_trail),
            "events": [_audit_to_dict(a) for a in rec.audit_trail],
        }

    if name == "get_session_summary":
        summary: dict[str, Any] = _session_state_dict(rec)
        summary["contract"] = _contract_to_dict(rec.current_contract) if rec.current_contract else None
        summary["errors"] = [_error_to_dict(e) for e in rec.error_log]
        summary["audit_trail"] = [_audit_to_dict(a) for a in rec.audit_trail]
        return summary

    return {"error": f"Unknown tool: {name}"}


# ── Entry point ───────────────────────────────────────────────────────────────

async def _main(demo: bool, session_file: str | None) -> None:
    ccs = CentralContractStore()

    if session_file and Path(session_file).exists():
        # Future: load serialised sessions from disk
        print(f"[CCS Server] session-file loading not yet implemented; starting empty", file=sys.stderr)
        demo = True

    if demo:
        sid = _populate_demo_session(ccs)
        print(f"[CCS Server] Demo session populated: {sid}", file=sys.stderr)
    else:
        print("[CCS Server] Started (empty CCS — waiting for ACP sessions)", file=sys.stderr)

    server = build_ccs_server(ccs)
    async with stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream, server.create_initialization_options())


def main() -> None:
    parser = argparse.ArgumentParser(description="ACP CCS MCP Server")
    parser.add_argument(
        "--demo",
        action="store_true",
        default=True,
        help="Pre-populate with a realistic demo session (default: True)",
    )
    parser.add_argument(
        "--no-demo",
        action="store_false",
        dest="demo",
        help="Start with an empty CCS",
    )
    parser.add_argument(
        "--session-file",
        default=None,
        metavar="PATH",
        help="Load serialised sessions from a JSON file",
    )
    args = parser.parse_args()
    asyncio.run(_main(args.demo, args.session_file))


if __name__ == "__main__":
    main()
