"""
mcp_server/client.py

Async context manager that starts the MCP server as a subprocess and
exposes a clean interface for listing tools and executing tool calls.

Usage:
    async with MCPToolClient("humaneval_derivative") as client:
        tools = client.tools                          # list[mcp.types.Tool]
        schemas = client.tools_as_claude_format()     # list[dict] for Claude API
        overhead = client.tools_list_token_estimate() # int — rough token count
        result = await client.call_tool("unit_test_runner", {"code": "..."})

The client is responsible only for MCP protocol communication.
The higher-level agent loop (Claude tool_use API) lives in agent.py.

Paper note (token accounting):
    tools_list_token_estimate() approximates the token cost every MCP client
    pays BEFORE any task work — the `tools/list` overhead that the current
    text-based simulation does not count.  When comparing token efficiency,
    this should be added to the MCP baseline's token total.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

# ── path setup ────────────────────────────────────────────────────────────────
_ROOT = Path(__file__).parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
import mcp.types as types


class MCPToolClient:
    """
    Async context manager wrapping an MCP server subprocess.

    Lifecycle:
        __aenter__: spawn server, initialize session, list tools
        __aexit__:  close session, terminate server process

    Attributes after entering:
        tools               Raw mcp.types.Tool list from tools/list
        session_id          MCP session identifier (from server init)
    """

    def __init__(
        self,
        scenario_name: str,
        corrupt_tool: str | None = None,
        server_module: str = "mcp_server.server",
    ) -> None:
        self.scenario_name = scenario_name
        self.corrupt_tool = corrupt_tool
        self.server_module = server_module
        self._session: ClientSession | None = None
        self._cm = None          # stdio_client context manager
        self._session_cm = None  # ClientSession context manager
        self.tools: list[types.Tool] = []

    async def __aenter__(self) -> "MCPToolClient":
        args = ["-m", self.server_module, "--scenario", self.scenario_name]
        if self.corrupt_tool:
            args += ["--corrupt-tool", self.corrupt_tool]

        server_params = StdioServerParameters(
            command=sys.executable,  # same Python interpreter as the host
            args=args,
        )

        self._cm = stdio_client(server_params)
        read, write = await self._cm.__aenter__()

        self._session_cm = ClientSession(read, write)
        self._session = await self._session_cm.__aenter__()
        await self._session.initialize()

        tools_result = await self._session.list_tools()
        self.tools = tools_result.tools
        return self

    async def __aexit__(self, *exc_info) -> None:
        if self._session_cm:
            await self._session_cm.__aexit__(*exc_info)
        if self._cm:
            await self._cm.__aexit__(*exc_info)

    async def call_tool(self, name: str, arguments: dict[str, Any]) -> str:
        """
        Call a tool on the MCP server.  Returns the tool's text result as a
        raw string (JSON-encoded dict in practice).
        """
        if self._session is None:
            raise RuntimeError("MCPToolClient must be used as an async context manager")
        result = await self._session.call_tool(name, arguments)
        # MCP returns list[TextContent | ImageContent | ...]; we only use text
        parts = [c.text for c in result.content if hasattr(c, "text")]
        return "\n".join(parts)

    # ── Tool schema helpers ───────────────────────────────────────────────────

    def tools_as_claude_format(self) -> list[dict]:
        """
        Convert the MCP tools list to the format Claude's API expects:
            [{"name": ..., "description": ..., "input_schema": {...}}, ...]

        This is the payload Claude receives BEFORE any task work — exactly
        the overhead that tools/list introduces.
        """
        return [
            {
                "name": t.name,
                "description": t.description or "",
                "input_schema": t.inputSchema,
            }
            for t in self.tools
        ]

    def tools_list_token_estimate(self) -> int:
        """
        Rough token estimate for the tools/list overhead.

        Claude counts tokens on tool schemas as part of input_tokens on the
        first API call.  We estimate this by serialising the tool definitions
        to JSON and dividing by 4 (conservative chars-per-token heuristic).

        For the paper: add this to the MCP baseline token total to make the
        comparison fair — the current simulation never pays this cost.
        """
        schema_text = json.dumps(self.tools_as_claude_format())
        return len(schema_text) // 4

    def tool_names(self) -> list[str]:
        return [t.name for t in self.tools]
