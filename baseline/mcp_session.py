"""
baseline/mcp_session.py

Stateless MCP-style baseline — Section 5.1 of the paper.

Simulates the minimal error-handling logic typical of production MCP deployments:
  1. Execute the task once
  2. On failure: attempt automatic repair (simple rule-based)
  3. Retry the same call up to N times
  4. If retries fail: optionally invoke a secondary helper agent

This is the "fire-and-forget" protocol that the paper argues is fundamentally
mismatched for multi-agent agentic workflows.

Key differences from ACP:
  - No session state: each attempt starts from scratch
  - No structured ErrorObject: failure is a boolean flag
  - No contract negotiation: no mutual understanding phase
  - No CCS: context is lost on failure
  - Recovery is application-layer complexity, not protocol-level
"""

from __future__ import annotations

import json
import re
import time
from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Optional

from acp.backend import BackendConfig
from acp.noise.injector import NoiseInjector
from acp.primitives import SessionMetrics, SessionState, TerminationReason

if TYPE_CHECKING:
    from acp.logger import RunLogger


@dataclass
class MCPMetrics:
    """Tracks the same metrics as SessionMetrics for fair comparison."""
    task_name: str
    noise_rate: float
    steps: int = 0
    retries: int = 0
    helper_agent_invocations: int = 0
    tokens: int = 0
    execute_tokens: int = 0    # tokens from main retry loop (pure task work)
    overhead_tokens: int = 0   # tokens from helper agent + tools/list overhead
    verify_count: int = 0      # number of _is_valid() calls (= execution attempts)
    # Real-MCP-server fields (populated by MCPAgentRunner, zero for text-based MCPSession)
    tools_list_tokens: int = 0  # tokens attributable to the tools/list schema payload
    tool_calls_made: int = 0    # number of MCP tool calls during generation
    success: bool = False
    start_time: float = field(default_factory=time.time)
    end_time: Optional[float] = None
    final_output: Optional[str] = None            # raw output that passed validation
    last_attempted_output: Optional[str] = None   # last output tried (set even on failure, for FN measurement)

    def to_session_metrics(self) -> SessionMetrics:
        """Convert to SessionMetrics for unified reporting."""
        m = SessionMetrics(
            session_id="mcp-" + str(int(self.start_time)),
            protocol="MCP",
            task_name=self.task_name,
            noise_rate=self.noise_rate,
            steps=self.steps,
            retries=self.retries,
            error_objects_issued=0,  # MCP has no ErrorObjects
            tokens=self.tokens,
            contract_revisions=0,
            negotiation_rounds=0,
            final_state=SessionState.COMMITTED if self.success else SessionState.ABORTED,
            termination_reason=(
                TerminationReason.CONTRACT_SATISFIED if self.success
                else TerminationReason.RETRY_LIMIT_EXCEEDED
            ),
            start_time=self.start_time,
            end_time=self.end_time,
        )
        return m


class MCPSession:
    """
    Stateless MCP-style session handler.

    Implements the baseline described in Algorithm 1 of the paper:
      - Step 1: Execute
      - Step 2: If invalid → AttemptRepair → Retry (up to N)
      - Step 3: If still invalid → invoke helper agent
    """

    SYSTEM_PROMPT = """You are an AI assistant executing a task via a stateless protocol.
Complete the task and return the result as JSON.
If given a previous failed attempt, try to fix it.
Always return valid JSON matching the required schema."""

    HELPER_SYSTEM_PROMPT = """You are a repair agent.
You receive a failed task output and must fix it.
Return ONLY the corrected JSON output with all required fields."""

    def __init__(
        self,
        max_retries: int = 3,
        use_helper_agent: bool = True,
        use_rule_repair: bool = True,
        noise_injector: Optional[NoiseInjector] = None,
        backend: Optional[BackendConfig] = None,
        verbose: bool = True,
        logger: Optional["RunLogger"] = None,
    ) -> None:
        self.max_retries = max_retries
        self.use_helper_agent = use_helper_agent
        self.use_rule_repair = use_rule_repair
        self.noise_injector = noise_injector
        self.verbose = verbose
        self.backend = backend or BackendConfig.anthropic()
        self.logger = logger
        self._session_id: Optional[str] = None  # set at start of run()
        self._client = self._build_client()

    def _build_client(self):
        if self.backend.backend == "anthropic":
            import anthropic
            return anthropic.Anthropic(api_key=self.backend.resolved_api_key)
        else:
            from openai import OpenAI
            return OpenAI(
                base_url=self.backend.base_url,
                api_key=self.backend.resolved_api_key,
            )

    def run(self, task_spec: dict) -> MCPMetrics:
        """
        Execute a task using stateless MCP-style protocol.

        No session state, no structured errors, no contract negotiation.
        Just: execute → repair → retry → helper agent.
        """
        import uuid
        self._session_id = "mcp-" + str(uuid.uuid4())[:8]

        metrics = MCPMetrics(
            task_name=task_spec.get("name", "unnamed"),
            noise_rate=self.noise_injector.noise_rate if self.noise_injector else 0.0,
        )

        task_prompt = self._build_task_prompt(task_spec)
        last_output: Optional[str] = None

        if self.verbose:
            print(f"\n[MCP] Starting task: {task_spec.get('name', 'unnamed')}")
        if self.logger:
            self.logger.protocol_event(self._session_id, "MCP_SESSION_START",
                                       f"task={task_spec.get('name', 'unnamed')}")

        # Main retry loop
        for attempt in range(self.max_retries + 1):
            metrics.steps += 1

            if attempt == 0:
                output, tokens = self._call(
                    self.SYSTEM_PROMPT,
                    [{"role": "user", "content": task_prompt}],
                    label="execute",
                )
            else:
                # Stateless retry: reconstruct context from scratch
                repair_prompt = self._build_repair_prompt(task_spec, last_output)
                output, tokens = self._call(
                    self.SYSTEM_PROMPT,
                    [{"role": "user", "content": repair_prompt}],
                    label="retry",
                )
                metrics.retries += 1

            metrics.tokens += tokens
            metrics.execute_tokens += tokens   # main-loop calls are pure task work

            # Apply noise injection
            if self.noise_injector:
                noisy = self.noise_injector.maybe_corrupt(
                    output,
                    available_tools=task_spec.get("available_tools", []),
                    required_fields=list(task_spec.get("output_fields", {}).keys())
                    if isinstance(task_spec.get("output_fields"), dict)
                    else task_spec.get("output_fields", []),
                    sensitive_fields=task_spec.get("noise_sensitive_fields"),
                )
                if self.noise_injector.last_was_corrupted and self.verbose:
                    print(f"[MCP] Noise injected: {self.noise_injector.last_noise_type.value}")
                output = noisy

            last_output = output

            # Attempt automatic repair (rule-based) — disabled when use_rule_repair=False
            # so that experiments can measure MCP without the SYNTAX_ERROR coupling
            repaired = self._attempt_repair(output, task_spec) if self.use_rule_repair else output
            if repaired != output:
                output = repaired
                last_output = output
                metrics.steps += 1  # repair = extra orchestration step

            # Validate
            metrics.verify_count += 1
            if self._is_valid(output, task_spec):
                metrics.success = True
                # Store normalized JSON string so oracle always receives parseable output
                parsed = self._extract_json(output)
                metrics.final_output = json.dumps(parsed) if parsed else output
                metrics.end_time = time.time()
                if self.verbose:
                    print(f"[MCP] SUCCESS on attempt {attempt + 1}")
                return metrics

            if self.verbose:
                print(f"[MCP] Attempt {attempt + 1} FAILED")

        # All retries exhausted — optionally invoke helper agent
        if self.use_helper_agent and last_output:
            if self.verbose:
                print("[MCP] Invoking helper agent for repair...")
            helper_output, helper_tokens = self._invoke_helper_agent(task_spec, last_output)
            metrics.tokens += helper_tokens
            metrics.overhead_tokens += helper_tokens   # helper agent = protocol overhead
            metrics.helper_agent_invocations += 1
            metrics.steps += 2  # helper invocation = extra steps

            metrics.verify_count += 1
            if self._is_valid(helper_output, task_spec):
                metrics.success = True
                helper_parsed = self._extract_json(helper_output)
                metrics.final_output = json.dumps(helper_parsed) if helper_parsed else helper_output
                if self.verbose:
                    print("[MCP] Helper agent SUCCESS")
            else:
                if self.verbose:
                    print("[MCP] Helper agent also FAILED — ABORT")

        # Save last attempted output for FN measurement (oracle on last try even when protocol failed)
        if last_output is not None:
            metrics.last_attempted_output = last_output

        metrics.end_time = time.time()
        if self.logger:
            sm = metrics.to_session_metrics()
            self.logger.session_complete(
                session_id=self._session_id,
                metrics={
                    "session_id": self._session_id,
                    "protocol": "MCP",
                    "task_name": metrics.task_name,
                    "noise_rate": metrics.noise_rate,
                    "steps": metrics.steps,
                    "retries": metrics.retries,
                    "tokens": metrics.tokens,
                    "success": metrics.success,
                    "duration_seconds": sm.duration_seconds,
                },
            )
        return metrics

    # ── Prompt Construction ──────────────────────────────────────────────────

    def _build_task_prompt(self, task_spec: dict) -> str:
        lines = [
            f"Task: {task_spec.get('goal', task_spec.get('name', ''))}",
            f"Required Output Schema: {task_spec.get('output_fields', {})}",
        ]
        if task_spec.get("available_tools"):
            lines.append(f"Available Tools: {', '.join(task_spec['available_tools'])}")
        if task_spec.get("constraints"):
            lines.append(f"Constraints: {'; '.join(task_spec['constraints'])}")
        lines.append("\nReturn ONLY valid JSON with all required fields.")
        return "\n".join(lines)

    def _build_repair_prompt(self, task_spec: dict, failed_output: Optional[str]) -> str:
        """Reconstruct context from scratch for a stateless retry."""
        lines = [
            "RETRY: Previous attempt failed. Fix the output.",
            "",
            f"Task: {task_spec.get('goal', task_spec.get('name', ''))}",
            f"Required Output Schema: {task_spec.get('output_fields', {})}",
        ]
        if failed_output:
            lines.append(f"\nPrevious Failed Output:\n{failed_output[:500]}")
        lines.append("\nReturn ONLY corrected valid JSON with ALL required fields.")
        return "\n".join(lines)

    # ── Rule-Based Repair ────────────────────────────────────────────────────

    def _attempt_repair(self, output: str, task_spec: dict) -> str:
        """
        Noise-specific structural repairs — simulates MCP application-layer error handling.

        Only called when use_rule_repair=True.  Handles noise-injected corruption:
          - SYNTAX_ERROR/missing_brace: append missing closing brace
          - SYNTAX_ERROR/extra_comma: remove trailing comma before }

        JSON extraction (markdown fences, prose wrapping) is NOT done here —
        that is handled unconditionally by _is_valid() via _extract_json(), which
        is symmetric with ACP's always-on _extract_json() logic.
        """
        stripped = output.strip()

        # Try to fix missing closing brace (SYNTAX_ERROR/missing_brace noise)
        if stripped.startswith("{") and not stripped.endswith("}"):
            candidate = stripped + "}"
            try:
                json.loads(candidate)
                return candidate
            except json.JSONDecodeError:
                pass

        # Try to fix trailing comma (SYNTAX_ERROR/extra_comma noise)
        candidate = re.sub(r",\s*}", "}", stripped)
        try:
            json.loads(candidate)
            return candidate
        except json.JSONDecodeError:
            pass

        return output  # give up, return as-is

    # ── Validation ───────────────────────────────────────────────────────────

    def _is_valid(self, output: str, task_spec: dict) -> bool:
        """
        Simple validation: parse JSON and check required fields are present.
        (MCP has no contract-level success_criteria verification)

        JSON extraction (markdown fences, prose wrapping) is always applied —
        this is basic output normalization, symmetric with what ACP's _extract_json
        does.  use_rule_repair controls only noise-specific structural repairs
        (missing brace, trailing comma) applied in _attempt_repair().
        """
        data = self._extract_json(output)
        if data is None:
            return False

        output_fields = task_spec.get("output_fields", {})
        required = (
            list(output_fields.keys())
            if isinstance(output_fields, dict)
            else output_fields
        )
        return all(field in data for field in required)

    @staticmethod
    def _extract_json(text: str) -> Optional[dict]:
        """Extract the first JSON object from a response string."""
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

    # ── Helper Agent ─────────────────────────────────────────────────────────

    def _invoke_helper_agent(self, task_spec: dict, failed_output: str) -> tuple[str, int]:
        """
        Invoke a secondary LLM agent to repair the output.
        This is the "additional computational overhead" the paper criticizes in MCP.
        """
        prompt = f"""The following output failed validation.  Fix it.

Task: {task_spec.get('goal', '')}
Required Fields: {task_spec.get('output_fields', {})}
Available Tools: {task_spec.get('available_tools', [])}

Failed Output:
{failed_output[:1000]}

Return ONLY valid JSON with ALL required fields from the schema."""

        return self._call(
            self.HELPER_SYSTEM_PROMPT,
            [{"role": "user", "content": prompt}],
            label="helper_agent",
        )

    # ── LLM Call ─────────────────────────────────────────────────────────────

    def _call(self, system: str, messages: list[dict], label: str = "") -> tuple[str, int]:
        if self.backend.backend == "anthropic":
            response = self._client.messages.create(
                model=self.backend.resolved_model,
                max_tokens=1024,
                temperature=0.3,
                system=system,
                messages=messages,
            )
            text = response.content[0].text
            tokens = response.usage.input_tokens + response.usage.output_tokens
        else:
            chat_messages = [{"role": "system", "content": system}] + messages
            response = self._client.chat.completions.create(
                model=self.backend.resolved_model,
                max_tokens=1024,
                temperature=0.3,
                messages=chat_messages,
            )
            text = response.choices[0].message.content or ""
            usage = response.usage
            tokens = (usage.prompt_tokens + usage.completion_tokens) if usage else 0

        if self.logger and label:
            self.logger.llm_call(
                agent_name="MCPAgent",
                label=label,
                system=system,
                messages=messages,
                response=text,
                tokens=tokens,
                session_id=self._session_id,
            )
        return text, tokens
