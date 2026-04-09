"""
acp/agents/responding.py

RespondingAgent — the Executor / Responder in an ACP session.

Responsibilities (Section 4.4 of the paper):
  1. interpret_contract()  — two-phase acknowledgment: capability check + semantic understanding
  2. execute()             — produce task output guided by the contract
  3. correct()             — self-correct given a structured ErrorObject (without session restart)

The self-correction loop (execute → ERROR → correct) is the core mechanism that
differentiates ACP from stateless protocols.  Instead of crashing on failure, the
agent receives structured feedback within the same session and retries without
loss of context.
"""

from __future__ import annotations

import json
import re
from typing import Optional

from acp.agents.base import BaseAgent
from acp.backend import BackendConfig
from acp.primitives import (
    AgentRole,
    Contract,
    ErrorObject,
    ExecutionResult,
    Interpretation,
)


class RespondingAgent(BaseAgent):
    """
    Claude-backed agent that interprets contracts, executes tasks, and
    self-corrects in response to structured ErrorObjects.
    """

    SYSTEM_PROMPT = """You are a RespondingAgent (Executor/Responder) in the Agent Contract Protocol (ACP).

Your role in the ACP session lifecycle:
1. INTERPRET — provide a two-phase acknowledgment of the contract:
   (a) Boolean: can you execute it?
   (b) Text: what do you understand the task to be?
2. EXECUTE — produce output that strictly satisfies the contract's output_schema and success_criteria
3. SELF-CORRECT — when you receive an ERROR_OBJECT, read it carefully and fix EXACTLY what it says

ACP PRINCIPLE: You operate within a stateful session. If your output fails validation,
you will receive a structured ERROR_OBJECT with specific guidance. Do NOT restart from scratch —
build on your previous attempt and fix only the identified issue.

When executing:
- Always output valid JSON if the contract specifies a JSON schema
- Include ALL required fields from output_schema
- Use ONLY tools listed in available_tools
- Meet ALL constraints specified in the contract

When self-correcting:
- Read the ERROR_OBJECT's correction_hint carefully
- Fix EXACTLY the issue identified (missing field, wrong type, wrong tool, etc.)
- Preserve all parts of your previous output that were correct

Always respond with the exact JSON structure requested."""

    def __init__(
        self,
        name: str = "Executor",
        backend: Optional[BackendConfig] = None,
        **kwargs,
    ) -> None:
        super().__init__(name=name, backend=backend, **kwargs)
        self.role = AgentRole.RESPONDING
        self._last_attempt: Optional[str] = None

    def reset(self) -> None:
        self._last_attempt = None

    # ── Contract Interpretation (two-phase ack) ──────────────────────────────

    def interpret_contract(self, contract: Contract) -> Interpretation:
        """
        Two-phase contract acknowledgment (Section 4.4):
          (a) Boolean capability check
          (b) Semantic interpretation text

        The RequestingAgent uses this to verify mutual understanding before
        allowing execution to begin.
        """
        prompt = f"""You have received the following ACP contract.  Provide your interpretation.

{contract.to_prompt_block()}

Respond with ONLY this JSON:
{{
  "can_execute": true or false,
  "understanding": "Your understanding of what the task requires (be specific)",
  "planned_approach": "Step-by-step description of how you will produce the output",
  "clarifications_needed": ["any ambiguities or missing info, or empty list"]
}}"""

        text, tokens = self._call(
            self.SYSTEM_PROMPT,
            [{"role": "user", "content": prompt}],
            label="interpret_contract",
        )
        data = self._extract_json(text)

        return Interpretation(
            can_execute=bool(data.get("can_execute", True)),
            understanding=data.get("understanding", ""),
            planned_approach=data.get("planned_approach", ""),
            clarifications_needed=data.get("clarifications_needed", []),
        )

    # ── Task Execution ───────────────────────────────────────────────────────

    def execute(self, contract: Contract, context: Optional[dict] = None) -> ExecutionResult:
        """
        Execute the task according to the agreed contract.

        Returns an ExecutionResult with the raw output and token metadata.
        The protocol layer applies noise injection AFTER this call (before
        verification), simulating hallucinations and tool-call errors.
        """
        context_block = ""
        if context:
            context_block = f"\nContext from previous steps:\n{json.dumps(context, indent=2)}\n"

        prompt = f"""Execute the following ACP contract task.

{contract.to_prompt_block()}
{context_block}
Produce the output that satisfies the contract.  Your output MUST:
1. Be valid JSON
2. Include ALL fields specified in output_schema with correct types
3. Use ONLY tools listed in available_tools (if any)
4. Satisfy ALL constraints listed in the contract

Respond with ONLY the JSON output object (no explanation, no markdown, just the JSON)."""

        text, tokens = self._call(
            self.SYSTEM_PROMPT,
            [{"role": "user", "content": prompt}],
            label="execute",
        )
        self._last_attempt = text

        parsed = self._try_parse_json(text)
        return ExecutionResult(
            raw_output=text,
            parsed_output=parsed,
            tokens_used=tokens,
        )

    # ── Self-Correction ──────────────────────────────────────────────────────

    def correct(
        self,
        contract: Contract,
        error: ErrorObject,
        previous_output: str,
    ) -> ExecutionResult:
        """
        Self-correct the previous output in response to an ErrorObject.

        This is the core recovery mechanism of ACP.  The session context is
        preserved — the agent receives the error feedback and corrects ONLY
        the identified issue without restarting from scratch.

        From the paper: "The agent can immediately retry or refine its output,
        guided by the same contract schema, without invoking external orchestration,
        spinning up additional agents, or restarting the workflow."
        """
        prompt = f"""Your previous output failed ACP contract validation.

{contract.to_prompt_block()}

Your Previous Output:
{previous_output}

{error.to_prompt_block()}

Instructions:
- Fix EXACTLY the issue identified in the ERROR_OBJECT
- Follow the correction_hint precisely
- Preserve all parts of your previous output that were correct
- Ensure the corrected output is valid JSON with ALL required fields

Respond with ONLY the corrected JSON output (no explanation, no markdown, just the JSON)."""

        text, tokens = self._call(
            self.SYSTEM_PROMPT,
            [{"role": "user", "content": prompt}],
            label="correct",
        )
        self._last_attempt = text

        parsed = self._try_parse_json(text)
        return ExecutionResult(
            raw_output=text,
            parsed_output=parsed,
            tokens_used=tokens,
        )

    # ── Helpers ──────────────────────────────────────────────────────────────

    @staticmethod
    def _extract_json(text: str) -> dict:
        try:
            return json.loads(text.strip())
        except json.JSONDecodeError:
            pass
        match = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.DOTALL)
        if match:
            try:
                return json.loads(match.group(1))
            except json.JSONDecodeError:
                pass
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if match:
            try:
                return json.loads(match.group(0))
            except json.JSONDecodeError:
                pass
        return {}

    @staticmethod
    def _try_parse_json(text: str) -> Optional[dict]:
        """Try to parse text as JSON; return None if it fails."""
        stripped = text.strip()
        try:
            return json.loads(stripped)
        except json.JSONDecodeError:
            pass
        match = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", stripped, re.DOTALL)
        if match:
            try:
                return json.loads(match.group(1))
            except json.JSONDecodeError:
                pass
        match = re.search(r"\{.*\}", stripped, re.DOTALL)
        if match:
            try:
                return json.loads(match.group(0))
            except json.JSONDecodeError:
                pass
        return None
