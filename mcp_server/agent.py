"""
mcp_server/agent.py

MCPAgentRunner: the real-MCP counterpart to baseline/mcp_session.py.

Architecture
------------
The current MCPSession (text-based simulation):
  Claude ← prompt → returns JSON answer → noise → _is_valid() → commit/retry

MCPAgentRunner (real MCP):
  Claude ← prompt + tool schemas → uses tool_use API → calls tools via MCP
         → server executes tools → results returned → Claude refines answer
         → final text output → noise → _is_valid() → commit/retry

Key points for the paper:
  1. Tool schemas are passed as part of the first API call — this is the
     tools/list overhead (tracked as tools_list_tokens).
  2. Claude can actually run its code/SQL via unit_test_runner/execute_sql
     during generation, making it more informed.  But semantic noise still
     corrupts the FINAL committed output — which MCP cannot detect.
  3. MCPAgentRunner returns MCPMetrics, the same type as MCPSession.run(),
     so it is a drop-in for future experiment versions (V7+).
  4. The `corrupt_tool` parameter enables the developer-side failure mode
     described in the paper: the tool server lies, MCP blindly commits.

Usage
-----
    runner = MCPAgentRunner(scenario_spec, noise_injector=injector, verbose=True)
    metrics = runner.run_sync()          # sync entry point
    # or: metrics = await runner.run()  # async entry point
"""

from __future__ import annotations

import asyncio
import json
import re
import time
from typing import Any, Optional

from acp.backend import BackendConfig
from acp.noise.injector import NoiseInjector
from acp.primitives import SessionMetrics, SessionState, TerminationReason
from baseline.mcp_session import MCPMetrics
from mcp_server.client import MCPToolClient


class MCPAgentRunner:
    """
    Runs a real MCP agent session: Claude + tool_use API + MCP server.

    Parameters
    ----------
    task_spec       : scenario dict (same format as MCPSession.run() expects)
    noise_injector  : if provided, corrupts final output before validation
    backend         : LLM backend config (default: Anthropic claude-sonnet-4-6)
    max_retries     : retry limit after failed validation (stateless, same as MCPSession)
    corrupt_tool    : if set, tell the MCP server to corrupt this tool's result
                      (developer-side failure mode demonstration)
    verbose         : print step-by-step progress
    """

    SYSTEM_PROMPT = (
        "You are an AI assistant connected to a tool server via the Model Context Protocol (MCP). "
        "Use the available tools to help you complete the task accurately. "
        "After using tools to verify your work, produce a final JSON answer "
        "that contains all required fields.\n"
        "Return ONLY the final JSON — no prose, no markdown fences."
    )

    RETRY_SYSTEM_PROMPT = (
        "You are an AI assistant retrying a failed task via MCP. "
        "The previous attempt did not produce a valid response. "
        "Use the available tools, then return ONLY valid JSON with all required fields."
    )

    def __init__(
        self,
        task_spec: dict,
        noise_injector: Optional[NoiseInjector] = None,
        backend: Optional[BackendConfig] = None,
        max_retries: int = 3,
        corrupt_tool: Optional[str] = None,
        verbose: bool = True,
    ) -> None:
        self.task_spec = task_spec
        self.noise_injector = noise_injector
        self.backend = backend or BackendConfig.anthropic_sonnet()
        self.max_retries = max_retries
        self.corrupt_tool = corrupt_tool
        self.verbose = verbose

    # ── Public entry points ───────────────────────────────────────────────────

    def run_sync(self) -> MCPMetrics:
        """Synchronous wrapper — use when the caller is not async."""
        return asyncio.run(self.run())

    async def run(self) -> MCPMetrics:
        """
        Full async session: start MCP server, run agent loop, return metrics.
        """
        scenario_name = self.task_spec.get("name", "")
        noise_rate = self.noise_injector.noise_rate if self.noise_injector else 0.0

        metrics = MCPMetrics(task_name=scenario_name, noise_rate=noise_rate)

        if self.verbose:
            print(f"\n[MCPAgent] Starting: {scenario_name}")

        async with MCPToolClient(scenario_name, corrupt_tool=self.corrupt_tool) as client:
            claude_tools = client.tools_as_claude_format()
            tools_list_tokens = client.tools_list_token_estimate()
            metrics.tools_list_tokens = tools_list_tokens
            metrics.overhead_tokens += tools_list_tokens

            if self.verbose:
                print(f"[MCPAgent] tools/list: {client.tool_names()} "
                      f"(~{tools_list_tokens} tokens overhead)")

            task_prompt = self._build_task_prompt()
            last_output: Optional[str] = None

            for attempt in range(self.max_retries + 1):
                metrics.steps += 1

                if attempt == 0:
                    system = self.SYSTEM_PROMPT
                    user_content = task_prompt
                else:
                    system = self.RETRY_SYSTEM_PROMPT
                    user_content = self._build_retry_prompt(last_output)
                    metrics.retries += 1

                output, call_tokens, n_tool_calls = await self._run_agent_turn(
                    system=system,
                    user_content=user_content,
                    claude_tools=claude_tools,
                    mcp_client=client,
                )
                metrics.tokens += call_tokens
                metrics.execute_tokens += call_tokens
                metrics.tool_calls_made += n_tool_calls
                metrics.steps += n_tool_calls  # each tool call is an extra step

                # Apply noise to final output (consistent with simulation framework)
                if self.noise_injector:
                    noisy = self.noise_injector.maybe_corrupt(
                        output,
                        available_tools=self.task_spec.get("available_tools", []),
                        required_fields=list(self.task_spec.get("output_fields", {}).keys())
                        if isinstance(self.task_spec.get("output_fields"), dict)
                        else self.task_spec.get("output_fields", []),
                        sensitive_fields=self.task_spec.get("noise_sensitive_fields"),
                    )
                    if self.noise_injector.last_was_corrupted and self.verbose:
                        print(f"[MCPAgent] Noise: {self.noise_injector.last_noise_type.value}")
                    output = noisy

                last_output = output
                metrics.verify_count += 1

                if self._is_valid(output):
                    parsed = self._extract_json(output)
                    metrics.final_output = json.dumps(parsed) if parsed else output
                    metrics.success = True
                    metrics.end_time = time.time()
                    if self.verbose:
                        print(f"[MCPAgent] SUCCESS on attempt {attempt + 1}")
                    return metrics

                if self.verbose:
                    print(f"[MCPAgent] Attempt {attempt + 1} FAILED validation")

        if last_output is not None:
            metrics.last_attempted_output = last_output
        metrics.end_time = time.time()
        return metrics

    # ── Agent turn: Claude tool_use loop ─────────────────────────────────────

    async def _run_agent_turn(
        self,
        system: str,
        user_content: str,
        claude_tools: list[dict],
        mcp_client: MCPToolClient,
    ) -> tuple[str, int, int]:
        """
        Run a single agent turn with Claude's tool_use API.

        Returns (final_text_output, total_tokens, n_tool_calls).
        Loops until Claude returns stop_reason='end_turn' or no tool_use blocks.
        """
        import anthropic
        client = anthropic.Anthropic(api_key=self.backend.resolved_api_key)

        messages: list[dict] = [{"role": "user", "content": user_content}]
        total_tokens = 0
        n_tool_calls = 0
        final_text = ""

        while True:
            response = client.messages.create(
                model=self.backend.resolved_model,
                max_tokens=2048,
                temperature=0.3,
                system=system,
                tools=claude_tools,
                messages=messages,
            )
            total_tokens += response.usage.input_tokens + response.usage.output_tokens

            # Collect text from this response turn
            text_parts = [b.text for b in response.content if hasattr(b, "text") and b.text]
            if text_parts:
                final_text = "\n".join(text_parts)

            # If Claude is done, return
            if response.stop_reason == "end_turn" or not any(
                getattr(b, "type", None) == "tool_use" for b in response.content
            ):
                break

            # Execute all tool calls in this response
            tool_results: list[dict] = []
            for block in response.content:
                if getattr(block, "type", None) != "tool_use":
                    continue
                n_tool_calls += 1
                tool_name = block.name
                tool_input = block.input or {}

                if self.verbose:
                    print(f"[MCPAgent]   → tool_use: {tool_name}({json.dumps(tool_input)[:80]})")

                raw = await mcp_client.call_tool(tool_name, tool_input)

                if self.verbose:
                    print(f"[MCPAgent]   ← result: {raw[:120]}")

                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": raw,
                })

            # Append assistant turn + tool results for next iteration
            messages.append({"role": "assistant", "content": response.content})
            messages.append({"role": "user", "content": tool_results})

        return final_text, total_tokens, n_tool_calls

    # ── Prompt construction ───────────────────────────────────────────────────

    def _build_task_prompt(self) -> str:
        spec = self.task_spec
        lines = [
            f"Task: {spec.get('goal', spec.get('name', ''))}",
            f"Required output schema: {json.dumps(spec.get('output_fields', {}), indent=2)}",
        ]
        if spec.get("constraints"):
            lines.append("Constraints:\n" + "\n".join(f"  - {c}" for c in spec["constraints"]))
        lines.append(
            "\nUse the available tools to verify your work, "
            "then return ONLY valid JSON with all required fields."
        )
        return "\n".join(lines)

    def _build_retry_prompt(self, last_output: Optional[str]) -> str:
        spec = self.task_spec
        lines = [
            "RETRY: The previous response failed validation. Correct the output.",
            "",
            f"Task: {spec.get('goal', spec.get('name', ''))}",
            f"Required output schema: {json.dumps(spec.get('output_fields', {}), indent=2)}",
        ]
        if last_output:
            lines.append(f"\nPrevious failed output:\n{last_output[:500]}")
        lines.append("\nUse tools to verify, then return ONLY valid JSON with ALL required fields.")
        return "\n".join(lines)

    # ── Validation (mirrors MCPSession._is_valid exactly) ────────────────────

    def _is_valid(self, output: str) -> bool:
        data = self._extract_json(output)
        if data is None:
            return False
        output_fields = self.task_spec.get("output_fields", {})
        required = list(output_fields.keys()) if isinstance(output_fields, dict) else output_fields
        return all(field in data for field in required)

    @staticmethod
    def _extract_json(text: str) -> Optional[dict]:
        stripped = text.strip() if text else ""
        try:
            return json.loads(stripped)
        except (json.JSONDecodeError, ValueError):
            pass
        match = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", stripped, re.DOTALL)
        if match:
            try:
                return json.loads(match.group(1))
            except (json.JSONDecodeError, ValueError):
                pass
        match = re.search(r"\{.*\}", stripped, re.DOTALL)
        if match:
            try:
                return json.loads(match.group(0))
            except (json.JSONDecodeError, ValueError):
                pass
        return None
