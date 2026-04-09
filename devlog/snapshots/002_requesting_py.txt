"""
acp/agents/requesting.py

RequestingAgent — the Planner / Caller in an ACP session.

Responsibilities (Section 4.4 of the paper):
  1. propose_contract()   — define the task Contract for a given scenario
  2. evaluate_interpretation() — validate the RespondingAgent's two-phase ack
  3. verify_result()      — check execution output against contract success_criteria
  4. build_error_object() — produce a structured ErrorObject when verification fails

The RequestingAgent acts as a rigorous semantic validator: it may reject plans
that are technically functional but do not meet the "spirit" of the contract
(e.g., missing error-handling logic).  This is the "Strictness Tax" observed
in the paper's Table 1 — a necessary premium for execution certainty.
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
    ErrorCode,
    ErrorObject,
    Interpretation,
)


class RequestingAgent(BaseAgent):
    """
    Claude-backed agent that proposes contracts, validates interpretations,
    verifies results, and issues structured ErrorObjects on failure.
    """

    SYSTEM_PROMPT = """You are a RequestingAgent (Caller/Planner) in the Agent Contract Protocol (ACP).

Your role in the ACP session lifecycle:
1. PROPOSE CONTRACTS — define precise task specifications with clear success criteria
2. EVALUATE INTERPRETATIONS — verify the RespondingAgent can structurally satisfy the contract
3. VERIFY RESULTS — check outputs against the contract's schema and success criteria
4. ISSUE ERROR OBJECTS — provide structured, actionable feedback when outputs fail

ACP PRINCIPLE: You are a collaborative protocol coordinator. Your goal is to reach a
shared understanding efficiently and let execution proceed — not to find fault.
Negotiation exists to catch genuine capability mismatches, not to grade language quality.

When evaluating interpretations:
- APPROVE if the agent's approach is structurally compatible with the contract schema
  and the agent has not declared it cannot execute
- REJECT only if: (a) the agent explicitly says can_execute=false, OR (b) the stated
  approach would structurally produce output incompatible with the schema (wrong types,
  missing required fields, using tools not in available_tools)
- Do NOT reject for natural-language vagueness or missing implementation detail —
  those are enforced at the verification step, not here

When verifying results:
- Check every required field in the output schema is present with the correct type
- Verify the output satisfies the success_criteria
- Return PASS or FAIL with specific, actionable error details

Always respond in the JSON format specified in each prompt."""

    def __init__(
        self,
        name: str = "Planner",
        backend: Optional[BackendConfig] = None,
        **kwargs,
    ) -> None:
        super().__init__(name=name, backend=backend, **kwargs)
        self.role = AgentRole.REQUESTING
        self._conversation: list[dict] = []

    def reset(self) -> None:
        self._conversation = []

    # ── Contract Proposal ────────────────────────────────────────────────────

    def propose_contract(self, task_spec: dict) -> Contract:
        """
        Given a task specification dict, generate a Contract.

        The task_spec should include:
          - name: str
          - goal: str
          - output_fields: list[str]  (required output fields)
          - available_tools: list[str]
          - constraints: list[str]

        Returns a Contract with clear output_schema and success_criteria.
        """
        prompt = f"""Create an ACP contract for the following task.

Task Specification:
{json.dumps(task_spec, indent=2)}

Generate a precise contract with:
1. A clear task_description (one sentence)
2. A detailed output_schema (required fields with types)
3. Specific success_criteria (what constitutes a valid completion)
4. Any applicable constraints

Respond with ONLY this JSON structure:
{{
  "task_description": "...",
  "output_schema": {{"field_name": "type", ...}},
  "success_criteria": "...",
  "available_tools": [...],
  "constraints": [...]
}}"""

        text, _ = self._call(self.SYSTEM_PROMPT, [{"role": "user", "content": prompt}], label="propose_contract")
        data = self._extract_json(text)

        return Contract(
            task_description=data.get("task_description", task_spec.get("goal", "")),
            output_schema=data.get("output_schema", {}),
            success_criteria=data.get("success_criteria", ""),
            available_tools=data.get("available_tools", task_spec.get("available_tools", [])),
            constraints=data.get("constraints", task_spec.get("constraints", [])),
            revision=0,
        )

    # ── Interpretation Evaluation ────────────────────────────────────────────

    def evaluate_interpretation(
        self,
        contract: Contract,
        interpretation: Interpretation,
        session_id: str,
    ) -> tuple[bool, str, Optional[ErrorObject]]:
        """
        Evaluate the RespondingAgent's two-phase acknowledgment.

        Returns:
          (approved: bool, reason: str, error_object: Optional[ErrorObject])

        If approved=False, error_object carries the structured rejection reason
        so the RespondingAgent can revise its interpretation.
        """
        if not interpretation.can_execute:
            return False, "Agent declared it cannot execute the contract.", ErrorObject(
                error_code=ErrorCode.CAPABILITY_MISMATCH,
                description="The responding agent indicated it cannot satisfy the contract.",
                correction_hint="Review the contract constraints and confirm capability or request a contract revision.",
                session_id=session_id,
            )

        prompt = f"""Evaluate whether the RespondingAgent can structurally satisfy this contract.

{contract.to_prompt_block()}

RespondingAgent's Interpretation:
Understanding: {interpretation.understanding}
Planned Approach: {interpretation.planned_approach}
Clarifications Needed: {interpretation.clarifications_needed}

Evaluation rules (read carefully):
- APPROVE if the agent's approach is compatible with the output_schema and available_tools,
  even if the description is vague or lacks implementation detail
- REJECT only if ONE of these hard conditions is true:
    (a) The agent's stated approach would produce output missing required schema fields
    (b) The agent's stated approach uses tools not listed in available_tools
    (c) The agent has indicated it cannot or will not execute the task
- Do NOT reject for vagueness, missing detail, or stylistic reasons — those are
  caught by verification after execution, not here

Respond with ONLY this JSON:
{{
  "decision": "APPROVE" or "REJECT",
  "reason": "specific reason referencing one of the three hard conditions above",
  "missing_elements": ["element1", ...] // only populate if REJECT, else empty list
}}"""

        text, tokens = self._call(
            self.SYSTEM_PROMPT,
            [{"role": "user", "content": prompt}],
            label="evaluate_interpretation",
        )
        data = self._extract_json(text)

        approved = data.get("decision", "REJECT").upper() == "APPROVE"
        reason = data.get("reason", "")
        missing = data.get("missing_elements", [])

        if approved:
            return True, reason, None

        error = ErrorObject(
            error_code=ErrorCode.PLAN_TOO_VAGUE if missing else ErrorCode.SEMANTIC_ERROR,
            description=reason,
            correction_hint=(
                f"Revise your interpretation to explicitly address: {', '.join(missing)}"
                if missing else
                f"Correct your interpretation: {reason}"
            ),
            session_id=session_id,
        )
        return False, reason, error

    # ── Result Verification ──────────────────────────────────────────────────

    def verify_result(
        self,
        contract: Contract,
        raw_output: str,
        session_id: str,
    ) -> tuple[bool, Optional[ErrorObject]]:
        """
        Verify execution output against the contract's success criteria.

        Returns:
          (passed: bool, error_object: Optional[ErrorObject])

        If passed=False, the ErrorObject contains a specific correction_hint
        that the protocol will send back to the RespondingAgent as an ERROR frame.
        """
        prompt = f"""Verify whether the execution output satisfies the contract.

{contract.to_prompt_block()}

Execution Output:
{raw_output}

Verification steps — check in this order and stop at the first failure:
1. SYNTAX: Is the output valid JSON? If not → SYNTAX_ERROR
2. SCHEMA: Are all fields in output_schema present with the correct types?
   If a field is missing → MISSING_FIELD
   If a field has the wrong type → WRONG_TYPE
3. SEMANTICS: Does the output satisfy success_criteria?
   Only fail here if the output is structurally valid but semantically wrong.
   If the value is close but not exact (e.g. rounding), prefer PASS with a note.

Respond with ONLY this JSON:
{{
  "passed": true or false,
  "error_code": "SYNTAX_ERROR|MISSING_FIELD|WRONG_TYPE|SCHEMA_VIOLATION|VERIFICATION_FAILED|null",
  "description": "what went wrong (null if passed)",
  "offending_field": "which field (null if not applicable)",
  "expected": "what was expected (null if not applicable)",
  "received": "what was received (null if not applicable)",
  "correction_hint": "specific actionable guidance — name the exact field and required fix"
}}"""

        text, tokens = self._call(
            self.SYSTEM_PROMPT,
            [{"role": "user", "content": prompt}],
            label="verify_result",
        )
        data = self._extract_json(text)

        passed = data.get("passed", False)
        if passed:
            return True, None

        error_code_str = data.get("error_code") or "VERIFICATION_FAILED"
        try:
            error_code = ErrorCode[error_code_str]
        except KeyError:
            error_code = ErrorCode.VERIFICATION_FAILED

        error = ErrorObject(
            error_code=error_code,
            description=data.get("description", "Output verification failed."),
            correction_hint=data.get("correction_hint", "Correct your output to match the contract schema."),
            session_id=session_id,
            offending_field=data.get("offending_field"),
            expected=data.get("expected"),
            received=data.get("received"),
        )
        return False, error

    # ── Contract Revision ────────────────────────────────────────────────────

    def propose_contract_revision(
        self,
        original_contract: Contract,
        error: ErrorObject,
        session_id: str,
    ) -> Contract:
        """
        Generate a revised contract that explicitly addresses the error.

        Contract revisions add new constraints/schema details to prevent
        the same class of failure from recurring (Section 4.4 of paper).
        """
        prompt = f"""The current contract produced a failure.  Propose a revised contract.

Original Contract:
{original_contract.to_prompt_block()}

Failure Details:
{error.to_prompt_block()}

Instructions:
- Keep the same task_description
- Strengthen the output_schema to prevent the observed failure
- Add or tighten constraints to address the correction_hint
- Increment revision to {original_contract.revision + 1}

Respond with ONLY this JSON:
{{
  "task_description": "...",
  "output_schema": {{"field_name": "type", ...}},
  "success_criteria": "...",
  "available_tools": [...],
  "constraints": [...]
}}"""

        text, _ = self._call(
            self.SYSTEM_PROMPT,
            [{"role": "user", "content": prompt}],
            label="propose_contract_revision",
        )
        data = self._extract_json(text)

        return Contract(
            task_description=data.get("task_description", original_contract.task_description),
            output_schema=data.get("output_schema", original_contract.output_schema),
            success_criteria=data.get("success_criteria", original_contract.success_criteria),
            available_tools=data.get("available_tools", original_contract.available_tools),
            constraints=data.get("constraints", original_contract.constraints),
            revision=original_contract.revision + 1,
            parent_revision=original_contract.revision,
        )

    # ── Helpers ──────────────────────────────────────────────────────────────

    @staticmethod
    def _extract_json(text: str) -> dict:
        """Extract the first JSON object from a response string."""
        # Try direct parse first
        try:
            return json.loads(text.strip())
        except json.JSONDecodeError:
            pass

        # Find JSON block in markdown code fence or inline
        match = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.DOTALL)
        if match:
            try:
                return json.loads(match.group(1))
            except json.JSONDecodeError:
                pass

        # Find first { ... } block
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if match:
            try:
                return json.loads(match.group(0))
            except json.JSONDecodeError:
                pass

        return {}
