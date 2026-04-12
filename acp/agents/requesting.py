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
        super().reset()
        self._conversation = []

    # ── Contract Proposal ────────────────────────────────────────────────────

    def propose_contract(self, task_spec: dict) -> Contract:
        """
        Given a task specification dict, generate a Contract.

        The output_schema and constraints are taken DIRECTLY from the task spec
        to prevent schema drift between the contract and the ground-truth evaluator.
        The LLM only writes a one-sentence task_description — it does not invent
        field names, format requirements, or success criteria.

        The task_spec should include:
          - name: str
          - goal: str
          - output_fields: dict[str, str]  (field → type hint)
          - available_tools: list[str]
          - constraints: list[str]
        """
        goal        = task_spec.get("goal", task_spec.get("name", ""))
        constraints = task_spec.get("constraints", [])
        output_fields = task_spec.get("output_fields", {})
        available_tools = task_spec.get("available_tools", [])

        # success_criteria is derived ONLY from constraints — not from goal.
        #
        # The goal text often contains input-spec values (e.g. "meal: $45.00") that
        # are meant to instruct the executor, NOT to constrain the verifier.  If the
        # goal text is embedded in success_criteria, the Stage 2 LLM verifier checks
        # those specific values (e.g. exact dollar amounts) even when the oracle does
        # not.  This produces false-negative verifier rejections at ε=0 (Strictness Tax).
        #
        # The correct separation:
        #   task_description  → executor gets task goal + input values (via goal text)
        #   success_criteria  → verifier gets only the machine-checkable output constraints
        #
        # When no constraints are provided, fall back to goal so the verifier still has
        # something meaningful to check.
        success_criteria = '; '.join(constraints) if constraints else goal

        # Use LLM only for the human-readable one-sentence task_description.
        # Feed it the full goal (including input-spec values) so the executor knows
        # exactly what to generate.
        prompt = f"""Write a single clear sentence describing this task for an executor agent.
Include any specific values mentioned in the goal (amounts, statuses, formats) so the
executor knows exactly what to produce.

Task goal: {goal}
Output fields: {list(output_fields.keys()) if isinstance(output_fields, dict) else output_fields}

Respond with ONLY: {{"task_description": "one sentence here"}}"""

        text, _ = self._call(
            self.SYSTEM_PROMPT,
            [{"role": "user", "content": prompt}],
            label="propose_contract",
        )
        data = self._extract_json(text)

        return Contract(
            task_description=data.get("task_description", goal),
            output_schema=output_fields,   # grounded in task spec — no LLM drift
            success_criteria=success_criteria,
            available_tools=available_tools,
            constraints=constraints,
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
        semantic_fn=None,
    ) -> tuple[bool, Optional[ErrorObject]]:
        """
        Verify execution output against the contract's success criteria.

        Two-stage verification:
          Stage 1 — Deterministic structural check (no LLM call):
            - JSON parse
            - Required fields present
            - Basic type compatibility
            This stage catches structural errors regardless of LLM quality and
            generates precise ErrorObjects that guide self-correction.

          Stage 2 — Semantic check (deterministic oracle OR LLM fallback):
            Only reached if Stage 1 passes.

            If `semantic_fn` is provided (a callable from the task spec's
            session_verifier), it is called instead of the LLM.  It must have
            signature: (output: str) -> tuple[bool, Optional[str]]
            where the str is an error detail / correction hint on failure.
            This eliminates LLM verification false negatives entirely for
            scenarios with deterministic acceptance criteria (test execution,
            SQL execution, schema validators).

            If `semantic_fn` is None, falls back to the LLM Stage 2 check.

        Returns:
          (passed: bool, error_object: Optional[ErrorObject])
        """
        import json as _json

        # ── Stage 1: Deterministic structural check ──────────────────────────
        stripped = raw_output.strip()

        # 1a. JSON parse
        try:
            data_obj = _json.loads(stripped)
        except (_json.JSONDecodeError, ValueError) as e:
            return False, ErrorObject(
                error_code=ErrorCode.SYNTAX_ERROR,
                description=f"Output is not valid JSON: {e}",
                correction_hint=(
                    "Return ONLY a valid JSON object. Do not include markdown "
                    "code fences, prose, or trailing commas. Ensure all braces "
                    "and quotes are properly closed."
                ),
                session_id=session_id,
                received=stripped[:200],
            )

        if not isinstance(data_obj, dict):
            return False, ErrorObject(
                error_code=ErrorCode.SCHEMA_VIOLATION,
                description=f"Output must be a JSON object, got {type(data_obj).__name__}",
                correction_hint="Return a JSON object {{ ... }}, not an array or primitive.",
                session_id=session_id,
                received=type(data_obj).__name__,
            )

        # 1b. Required fields present
        schema = contract.output_schema  # dict[str, type_hint_str]
        required_fields = list(schema.keys()) if isinstance(schema, dict) else []
        for field_name in required_fields:
            if field_name not in data_obj:
                return False, ErrorObject(
                    error_code=ErrorCode.MISSING_FIELD,
                    description=f"Required field '{field_name}' is missing from the output.",
                    correction_hint=(
                        f"Add the missing field '{field_name}' with type "
                        f"'{schema.get(field_name, 'unknown')}' to your JSON output."
                    ),
                    session_id=session_id,
                    offending_field=field_name,
                    expected=schema.get(field_name),
                    received="<missing>",
                )

        # 1c. Basic type compatibility (string hints: "string", "int"/"integer",
        #     "float"/"number", "bool"/"boolean", "list"/"array", "dict"/"object")
        _TYPE_MAP = {
            "string": str,  "str": str,
            "int": (int, float),  "integer": (int, float),
            "float": (int, float),  "number": (int, float),
            "bool": bool,  "boolean": bool,
            "list": list,  "array": list,
            "dict": dict,  "object": dict,
        }
        if isinstance(schema, dict):
            for field_name, type_hint in schema.items():
                if field_name not in data_obj:
                    continue  # already caught above
                expected_py = _TYPE_MAP.get(str(type_hint).lower().strip())
                if expected_py and not isinstance(data_obj[field_name], expected_py):
                    # bool is a subclass of int in Python — skip int checks for bools
                    if expected_py in ((int, float),) and isinstance(data_obj[field_name], bool):
                        return False, ErrorObject(
                            error_code=ErrorCode.WRONG_TYPE,
                            description=(
                                f"Field '{field_name}' has type bool but expected numeric."
                            ),
                            correction_hint=(
                                f"Set '{field_name}' to a number, not true/false."
                            ),
                            session_id=session_id,
                            offending_field=field_name,
                            expected=type_hint,
                            received=type(data_obj[field_name]).__name__,
                        )
                    elif not isinstance(data_obj[field_name], expected_py):
                        return False, ErrorObject(
                            error_code=ErrorCode.WRONG_TYPE,
                            description=(
                                f"Field '{field_name}' has wrong type: "
                                f"expected {type_hint}, got {type(data_obj[field_name]).__name__}."
                            ),
                            correction_hint=(
                                f"Change '{field_name}' to type {type_hint}. "
                                f"Current value: {repr(data_obj[field_name])[:80]}"
                            ),
                            session_id=session_id,
                            offending_field=field_name,
                            expected=type_hint,
                            received=type(data_obj[field_name]).__name__,
                        )

        # ── Stage 2: Semantic check ───────────────────────────────────────────
        # Deterministic oracle (semantic_fn) takes priority over LLM check.
        # This eliminates false negatives for scenarios with executable oracles.
        if semantic_fn is not None:
            try:
                result = semantic_fn(raw_output)
                sem_passed, detail = (result if isinstance(result, tuple) else (result, None))
            except Exception as exc:
                sem_passed, detail = False, f"Verifier raised exception: {exc}"

            if sem_passed:
                return True, None

            return False, ErrorObject(
                error_code=ErrorCode.VERIFICATION_FAILED,
                description=detail or "Output did not satisfy the acceptance criteria.",
                correction_hint=(
                    detail or
                    "Fix the output so it satisfies all stated constraints and passes execution."
                ),
                session_id=session_id,
            )

        # ── Stage 2b: LLM semantic check (fallback when no oracle) ───────────
        # IMPORTANT: only fail on explicit violations of the stated constraints.
        # Do NOT invent format requirements or additional rules not in the contract.
        prompt = f"""The execution output has passed structural validation (valid JSON, all
required fields present with correct types).

Now verify SEMANTIC correctness against the explicit constraints below.

{contract.to_prompt_block()}

Execution Output (structurally valid):
{raw_output}

Verification rules:
- Check ONLY the constraints listed in the contract above
- If a computed field (e.g. total, sum, product) is required, verify the math
- If an enum value is required (e.g. status, type), verify it is one of the allowed values
- Do NOT invent format requirements (e.g. ID patterns, date formats) not stated in the contract
- If the output satisfies all stated constraints, return passed=true even if you would
  personally prefer different formatting or naming

Respond with ONLY this JSON:
{{
  "passed": true or false,
  "error_code": "SEMANTIC_ERROR|VERIFICATION_FAILED|null",
  "description": "which explicit constraint was violated (null if passed)",
  "offending_field": "which field has the wrong value (null if not applicable)",
  "expected": "what value/constraint was expected (null if not applicable)",
  "received": "what value was actually present (null if not applicable)",
  "correction_hint": "name the exact field and the specific constraint it must satisfy"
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
