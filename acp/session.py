"""
acp/session.py

ACPSession — the stateful protocol orchestrator.

This class is the "stateful proxy" described in the paper.  It:
  1. Manages the session FSM
  2. Mediates all message exchanges between agents
  3. Persists state in the CCS after every transition
  4. Converts verification failures into ErrorObjects (not crashes)
  5. Enforces bounded retries
  6. Logs all protocol events for the audit trail

The session lifecycle follows Figure 3 of the paper exactly:

  INIT → NEGOTIATING → (AGREED | NEGOTIATING loop)
       → EXECUTING  → (HOLD ↔ EXECUTING)
       → VERIFYING  → (COMMITTED | EXECUTING retry | ABORTED)

KEY INVARIANT: When an agent produces invalid output, the session does NOT
terminate.  Instead, an ErrorObject is sent back and the RespondingAgent
corrects within the same session.  This is the fundamental difference from
stateless protocols where a 400 error destroys all accumulated context.
"""

from __future__ import annotations

import time
from dataclasses import asdict, dataclass
from typing import TYPE_CHECKING, Optional

from acp.ccs import CentralContractStore
from acp.commitment import build_commitment_certificate
from acp.fsm import InvalidTransitionError, SessionFSM
from acp.noise.injector import NoiseInjector
from acp.primitives import (
    AgentRole,
    Contract,
    ErrorCode,
    ErrorObject,
    ExecutionResult,
    Interpretation,
    SessionMetrics,
    SessionState,
    TerminationReason,
)
from acp.commitment import VerifierBinding

if TYPE_CHECKING:
    from acp.logger import RunLogger


@dataclass
class SessionConfig:
    """Configuration for an ACP session."""
    max_negotiation_rounds: int = 3    # max REJECT→renegotiate cycles
    max_retries: int = 3               # max ERROR→correct cycles (paper uses ~3)
    hold_timeout_seconds: float = 30.0 # abort if HOLD persists beyond this
    require_commitment_certificate: bool = False
    verifier_binding: Optional[VerifierBinding] = None


class ACPSession:
    """
    Orchestrates a single ACP session between a RequestingAgent and a RespondingAgent.

    The session is created by the Protocol layer and runs until COMMITTED or ABORTED.
    All state is persisted in the CCS, making the session recoverable if an individual
    agent's context is lost.
    """

    def __init__(
        self,
        session_id: str,
        ccs: CentralContractStore,
        config: Optional[SessionConfig] = None,
        noise_injector: Optional[NoiseInjector] = None,
        session_verifier=None,
        verbose: bool = True,
        logger: Optional["RunLogger"] = None,
    ) -> None:
        # session_verifier: Optional[Callable[[str], tuple[bool, Optional[str]]]]
        # When provided, replaces the LLM Stage 2 semantic check in verify_result().
        # Signature: (raw_output: str) -> (passed: bool, error_detail: Optional[str])
        # Used for scenarios with deterministic acceptance criteria (test execution,
        # SQL execution) — eliminates LLM verification false negatives entirely.
        self.session_id = session_id
        self.ccs = ccs
        self.config = config or SessionConfig()
        self.noise_injector = noise_injector
        self.session_verifier = session_verifier
        self.verbose = verbose
        self.logger = logger
        self.fsm = SessionFSM(session_id)
        self._metrics = SessionMetrics(
            session_id=session_id,
            protocol="ACP",
            task_name="",
            noise_rate=noise_injector.noise_rate if noise_injector else 0.0,
        )
        if self.config.require_commitment_certificate and self.config.verifier_binding is None:
            raise ValueError(
                "verifier_binding is required when commitment certificates are enabled"
            )

    # ── Public Entry Point ───────────────────────────────────────────────────

    def run(
        self,
        requesting_agent,
        responding_agent,
        task_spec: dict,
    ) -> SessionMetrics:
        """
        Execute a complete ACP session lifecycle.

        Args:
            requesting_agent:  A RequestingAgent instance
            responding_agent:  A RespondingAgent instance
            task_spec:         Task specification dict (name, goal, etc.)

        Returns:
            SessionMetrics with TCR, steps, retries, error_objects, tokens
        """
        self._metrics.task_name = task_spec.get("name", "unnamed")
        self.task_spec = task_spec  # stored so noise injector can read sensitive_fields
        requesting_agent.reset()
        responding_agent.reset()

        # Store agent refs for token accounting at finalize time
        self._requesting_agent = requesting_agent
        self._responding_agent = responding_agent

        # Give agents the session context so LLM calls are tagged correctly
        requesting_agent._current_session_id = self.session_id
        responding_agent._current_session_id = self.session_id

        # Resolve display names defensively (mock agents may not have .name)
        self._req_name  = getattr(requesting_agent,  "name", "RequestingAgent")
        self._resp_name = getattr(responding_agent, "name", "RespondingAgent")

        self._log("SESSION START", f"task={self._metrics.task_name}")

        try:
            # ── Phase 1: HELLO handshake ─────────────────────────────────
            self._transition(SessionState.NEGOTIATING, "HELLO handshake accepted")
            self._metrics.steps += 1

            # ── Phase 2: Contract proposal ───────────────────────────────
            contract = requesting_agent.propose_contract(task_spec)
            self.ccs.set_contract(self.session_id, contract, "initial", AgentRole.REQUESTING)
            self._metrics.steps += 1
            self._log("CONTRACT ISSUED", f"Rev {contract.revision}: {contract.task_description[:60]}")

            # ── Phase 3: Negotiation loop ────────────────────────────────
            agreed_contract = self._run_negotiation(
                contract, requesting_agent, responding_agent
            )
            if agreed_contract is None:
                # Negotiation failed (capability mismatch or round limit exceeded)
                return self._finalize(TerminationReason.CAPABILITY_MISMATCH)

            # ── Phase 4: Execution + Verification loop ───────────────────
            self._transition(SessionState.EXECUTING, "BEGIN_TASK")
            self._log("BEGIN_TASK", f"Contract Rev {agreed_contract.revision}")
            self._metrics.steps += 1

            success = self._run_execution_loop(
                agreed_contract, requesting_agent, responding_agent
            )

            if success:
                self.ccs.commit(self.session_id)
                self._transition_to_committed()
                return self._finalize(TerminationReason.CONTRACT_SATISFIED)
            else:
                self.ccs.abort(self.session_id, TerminationReason.RETRY_LIMIT_EXCEEDED)
                self._transition(SessionState.ABORTED, "retry limit exceeded")
                return self._finalize(TerminationReason.RETRY_LIMIT_EXCEEDED)

        except Exception as exc:
            self._log("INTERNAL ERROR", str(exc))
            self._metrics.exception_detail = str(exc)
            if not self.fsm.state.is_terminal:
                self.ccs.abort(self.session_id, TerminationReason.EXPLICIT_ABORT, str(exc))
                self._try_abort(f"exception: {exc}")
            return self._finalize(TerminationReason.EXPLICIT_ABORT)

    # ── Negotiation Phase ────────────────────────────────────────────────────

    def _run_negotiation(
        self,
        initial_contract: Contract,
        requesting_agent,
        responding_agent,
    ) -> Optional[Contract]:
        """
        Run the negotiation loop until AGREED or max rounds exceeded.

        Loop:
          1. RespondingAgent interprets contract → Interpretation
          2. RequestingAgent evaluates → APPROVE or REJECT
          3. If REJECT: issue ErrorObject, increment round, loop
          4. If APPROVE: transition to AGREED, return contract
        """
        current_contract = initial_contract

        for round_num in range(1, self.config.max_negotiation_rounds + 1):
            self._log("NEGOTIATING", f"Round {round_num}")
            self._metrics.steps += 1

            # RespondingAgent interprets the contract
            interpretation: Interpretation = responding_agent.interpret_contract(current_contract)

            self._log(
                "INTERPRET",
                f"can_execute={interpretation.can_execute} | "
                f"{interpretation.understanding[:60]}...",
            )
            # Log full interpretation content
            self._log_output(
                stage="interpret_contract",
                agent_name=self._resp_name,
                raw_output=(
                    f"can_execute: {interpretation.can_execute}\n"
                    f"understanding: {interpretation.understanding}\n"
                    f"planned_approach: {interpretation.planned_approach}\n"
                    f"clarifications_needed: {interpretation.clarifications_needed}"
                ),
            )
            self._metrics.steps += 1

            # RequestingAgent evaluates the interpretation
            approved, reason, error = requesting_agent.evaluate_interpretation(
                current_contract, interpretation, self.session_id
            )
            self._metrics.steps += 1

            decision = "APPROVE" if approved else "REJECT"
            self._log_analysis(
                stage="evaluate_interpretation",
                agent_name=self._req_name,
                decision=decision,
                detail=reason,
                content={
                    "decision": decision,
                    "reason": reason,
                    "error": error.to_prompt_block() if error else None,
                },
            )

            if approved:
                self._log("APPROVE", reason[:80])
                self._transition(SessionState.AGREED, f"APPROVE after round {round_num}")
                self.ccs.increment_negotiation(self.session_id)
                self._metrics.negotiation_rounds = round_num
                return current_contract

            # REJECT — renegotiation
            self._log("REJECT", reason[:80])
            self.ccs.log_error(self.session_id, error)
            self.ccs.increment_negotiation(self.session_id)
            self._metrics.error_objects_issued += 1
            self._metrics.steps += 1

            if not interpretation.can_execute:
                self._log("ABORT", "RespondingAgent declared capability mismatch")
                return None

            # Generate a revised contract to address the rejection
            if round_num < self.config.max_negotiation_rounds:
                current_contract = requesting_agent.propose_contract_revision(
                    current_contract, error, self.session_id
                )
                self.ccs.set_contract(
                    self.session_id, current_contract,
                    f"Rev after negotiation rejection round {round_num}",
                    AgentRole.REQUESTING,
                )
                self._metrics.contract_revisions += 1
                self._log("CONTRACT_REV", f"→ Rev {current_contract.revision}")
            else:
                self._log("ABORT", "Max negotiation rounds exceeded")
                return None

        return None

    # ── Execution + Verification Loop ────────────────────────────────────────

    def _run_execution_loop(
        self,
        contract: Contract,
        requesting_agent,
        responding_agent,
    ) -> bool:
        """
        Run the execute → verify → [error → correct] loop.

        Returns True if the task was committed, False if retries exhausted.

        This is the core reliability mechanism of ACP.  Failures do NOT
        terminate the session — they generate ErrorObjects and the agent
        self-corrects within the same session context.
        """
        current_contract = contract
        last_output: Optional[str] = None

        for attempt in range(self.config.max_retries + 1):
            self._log("EXECUTING", f"Attempt {attempt + 1}")

            # Execute (or self-correct if this is a retry)
            if attempt == 0 or last_output is None:
                result: ExecutionResult = responding_agent.execute(current_contract)
            else:
                error_obj = self._last_error_object
                result = responding_agent.correct(current_contract, error_obj, last_output)

            self._metrics.steps += 1

            # Log agent raw output (pre-noise)
            agent_stage = "execute" if attempt == 0 or last_output is None else "correct"
            self._log_output(
                stage=agent_stage,
                agent_name=self._resp_name,
                raw_output=result.raw_output,
            )

            # Apply noise injection (simulates hallucinations / tool-call errors)
            raw_output = result.raw_output
            if self.noise_injector:
                noisy_output = self.noise_injector.maybe_corrupt(
                    raw_output,
                    available_tools=current_contract.available_tools,
                    required_fields=list(current_contract.output_schema.keys()),
                    sensitive_fields=self.task_spec.get("noise_sensitive_fields"),
                )
                if self.noise_injector.last_was_corrupted:
                    noise_type = self.noise_injector.last_noise_type.value
                    self._log(
                        "NOISE INJECTED",
                        f"type={noise_type}",
                    )
                    self._log_analysis(
                        stage="noise_injection",
                        agent_name="NoiseInjector",
                        decision="CORRUPTED",
                        detail=f"noise_type={noise_type}",
                        content={"original": raw_output, "corrupted": noisy_output, "noise_type": noise_type},
                    )
                raw_output = noisy_output

            last_output = raw_output
            self.ccs.cache_result(self.session_id, result)

            # Transition to VERIFYING
            self._transition(SessionState.VERIFYING, f"END_TASK attempt {attempt + 1}")
            self._metrics.steps += 1

            # Verify result against contract.
            # Pass session_verifier (deterministic oracle) when available — it replaces
            # the LLM Stage 2 check, eliminating false negatives for executable scenarios.
            passed, error_obj = requesting_agent.verify_result(
                current_contract, raw_output, self.session_id,
                semantic_fn=self.session_verifier,
            )
            self._metrics.steps += 1
            self._metrics.verify_count += 1

            verify_decision = "PASS" if passed else "FAIL"
            self._log_analysis(
                stage="verify_result",
                agent_name=self._req_name,
                decision=verify_decision,
                detail=(
                    "Output satisfies contract"
                    if passed
                    else f"{error_obj.error_code.value}: {error_obj.description[:80]}"
                ),
                content=(
                    {"passed": True}
                    if passed
                    else {
                        "passed": False,
                        "error_code": error_obj.error_code.value,
                        "description": error_obj.description,
                        "correction_hint": error_obj.correction_hint,
                        "offending_field": error_obj.offending_field,
                        "expected": error_obj.expected,
                        "received": error_obj.received,
                    }
                ),
            )

            # Always record the last attempted output for FN measurement.
            # On COMMIT this becomes final_output; on ABORT it lets us check
            # whether the oracle would have accepted the last attempt.
            self._metrics.last_attempted_output = raw_output

            if passed:
                if self.config.require_commitment_certificate:
                    try:
                        certificate = build_commitment_certificate(
                            session_id=self.session_id,
                            contract=asdict(current_contract),
                            output=raw_output,
                            verifier=self.config.verifier_binding,
                            trace={
                                "attempt": attempt + 1,
                                "verification": "PASS",
                                "error_count": self._metrics.error_objects_issued,
                            },
                        )
                        self.ccs.set_commitment_certificate(self.session_id, certificate)
                    except Exception as exc:
                        self._log("CERTIFICATE ERROR", str(exc))
                        self._metrics.exception_detail = str(exc)
                        return False
                self._log("VERIFY PASS", "Output satisfies contract — issuing COMMIT")
                self._metrics.final_output = raw_output
                return True

            # Verification failed
            self._log(
                "VERIFY FAIL",
                f"{error_obj.error_code.value}: {error_obj.description[:60]}",
            )
            self.ccs.log_error(self.session_id, error_obj)
            self._metrics.error_objects_issued += 1
            self._metrics.retries += 1
            self._last_error_object = error_obj

            if attempt < self.config.max_retries:
                # Issue CONTRACT_REV if the error warrants a schema update
                if error_obj.error_code in (
                    ErrorCode.MISSING_FIELD,
                    ErrorCode.SCHEMA_VIOLATION,
                    ErrorCode.HALLUCINATED_TOOL,
                    ErrorCode.WRONG_TYPE,
                ):
                    current_contract = requesting_agent.propose_contract_revision(
                        current_contract, error_obj, self.session_id
                    )
                    self.ccs.set_contract(
                        self.session_id, current_contract,
                        f"Rev after {error_obj.error_code.value}",
                        AgentRole.REQUESTING,
                    )
                    self._metrics.contract_revisions += 1
                    self._log("CONTRACT_REV", f"→ Rev {current_contract.revision}")

                # Retry: VERIFYING → EXECUTING
                self._transition(SessionState.EXECUTING, f"retry attempt {attempt + 2}")
                self._metrics.steps += 1
            else:
                # Max retries reached: VERIFYING → ABORTED
                self._log("RETRY LIMIT", f"exceeded after {attempt + 1} attempts")
                return False

        return False

    # ── FSM Helpers ──────────────────────────────────────────────────────────

    def _transition(self, target: SessionState, detail: str = "") -> None:
        """Move the FSM and sync the CCS state."""
        try:
            self.fsm.transition(target)
            self.ccs.update_state(self.session_id, target, detail)
            self._log("FSM", f"→ {target.value}")
        except InvalidTransitionError as e:
            self._log("FSM ERROR", str(e))
            raise

    def _transition_to_committed(self) -> None:
        self.fsm.transition(SessionState.COMMITTED)
        self._log("FSM", f"→ COMMITTED")

    def _try_abort(self, detail: str = "") -> None:
        try:
            self.fsm.transition(SessionState.ABORTED)
            self.ccs.update_state(self.session_id, SessionState.ABORTED, detail)
        except Exception:
            pass  # already terminal

    # ── Finalization ─────────────────────────────────────────────────────────

    def _finalize(self, reason: TerminationReason) -> SessionMetrics:
        # Sum ALL LLM tokens from both agents — propose_contract, interpret_contract,
        # evaluate_interpretation, verify_result, execute, correct, revisions — everything.
        req_tokens  = getattr(self._requesting_agent,  "_total_tokens", 0)
        resp_tokens = getattr(self._responding_agent, "_total_tokens", 0)
        self._metrics.tokens = req_tokens + resp_tokens

        # execute_tokens = RespondingAgent's task-execution calls only (pure agentic work)
        resp_by_label = getattr(self._responding_agent, "_tokens_by_label", {})
        self._metrics.execute_tokens = (
            resp_by_label.get("execute", 0) + resp_by_label.get("correct", 0)
        )

        # overhead_tokens = everything else (negotiation + verification + revisions)
        self._metrics.overhead_tokens = self._metrics.tokens - self._metrics.execute_tokens

        self._metrics.finalize(self.fsm.state, reason)
        self._log(
            "SESSION END",
            f"state={self.fsm.state.value} | reason={reason.value} | "
            f"steps={self._metrics.steps} | retries={self._metrics.retries} | "
            f"tokens={self._metrics.tokens}",
        )
        if self.logger:
            self.logger.session_complete(
                session_id=self.session_id,
                metrics=_metrics_to_dict(self._metrics),
                audit_trail=_audit_to_list(self.ccs.get_audit_trail(self.session_id)),
            )
        return self._metrics

    # ── Logging ──────────────────────────────────────────────────────────────

    def _log(self, event: str, detail: str = "") -> None:
        if self.verbose:
            ts = time.strftime("%H:%M:%S")
            prefix = f"[{ts}] [{self.session_id[:8]}]"
            print(f"{prefix} {event:<20} {detail}")
        if self.logger:
            self.logger.protocol_event(self.session_id, event, detail)

    def _log_output(self, stage: str, agent_name: str, raw_output: str) -> None:
        """Log the raw agent output — truncated on console, full in structured log."""
        if self.verbose:
            ts = time.strftime("%H:%M:%S")
            prefix = f"[{ts}] [{self.session_id[:8]}]"
            snippet = raw_output[:200].replace("\n", " ")
            ellipsis = "..." if len(raw_output) > 200 else ""
            print(f"{prefix} {'OUTPUT (' + agent_name + ')':<20} {snippet}{ellipsis}")
        if self.logger:
            self.logger.analysis_event(
                session_id=self.session_id,
                stage=stage,
                agent=agent_name,
                content=raw_output,
                decision=None,
                detail=f"len={len(raw_output)}",
            )

    def _log_analysis(
        self,
        stage: str,
        agent_name: str,
        decision: str,
        detail: str,
        content: object = None,
    ) -> None:
        """Log an evaluation/analysis decision — on console as a summary, full in structured log."""
        if self.verbose:
            ts = time.strftime("%H:%M:%S")
            prefix = f"[{ts}] [{self.session_id[:8]}]"
            print(f"{prefix} {'EVAL (' + agent_name + ')':<20} [{decision}] {detail[:120]}")
        if self.logger:
            self.logger.analysis_event(
                session_id=self.session_id,
                stage=stage,
                agent=agent_name,
                content=content,
                decision=decision,
                detail=detail,
            )


# ── Helpers for structured logging ───────────────────────────────────────────

def _metrics_to_dict(m: SessionMetrics) -> dict:
    return {
        "session_id": m.session_id,
        "protocol": m.protocol,
        "task_name": m.task_name,
        "noise_rate": m.noise_rate,
        "steps": m.steps,
        "retries": m.retries,
        "error_objects_issued": m.error_objects_issued,
        "tokens": m.tokens,
        "contract_revisions": m.contract_revisions,
        "negotiation_rounds": m.negotiation_rounds,
        "final_state": m.final_state.value,
        "termination_reason": m.termination_reason.value if m.termination_reason else None,
        "success": m.success,
        "duration_seconds": m.duration_seconds,
    }


def _audit_to_list(entries) -> list:
    return [
        {
            "ts": e.timestamp,
            "event": e.event,
            "state_before": e.state_before.value,
            "state_after": e.state_after.value,
            "detail": e.detail,
        }
        for e in entries
    ]
