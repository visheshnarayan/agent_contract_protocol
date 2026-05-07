"""
tests/test_protocol.py

Protocol-level unit tests — zero LLM calls.

These tests verify that the ACP protocol mechanics are correct
independent of any LLM backend.  They use deterministic mock agents
so results are reproducible and fast.

Run:
  uv run python -m pytest tests/test_protocol.py -v
"""

import json
import pytest # pyright: ignore[reportMissingImports]

from acp.ccs import CentralContractStore
from acp.fsm import InvalidTransitionError, SessionFSM, VALID_TRANSITIONS
from acp.noise.injector import NoiseInjector
from acp.primitives import (
    Contract,
    ErrorCode,
    ErrorObject,
    ExecutionResult,
    Interpretation,
    NoiseType,
    SessionState,
    TerminationReason,
)
from acp.session import ACPSession, SessionConfig


# ── Shared helpers ────────────────────────────────────────────────────────────

def make_contract(revision: int = 0) -> Contract:
    return Contract(
        task_description="Generate a product order JSON",
        output_schema={"product_id": "str", "quantity": "int", "price_usd": "float"},
        success_criteria="All three fields present with correct types",
        available_tools=["json_validator"],
        constraints=["quantity must be > 0"],
        revision=revision,
    )


GOOD_OUTPUT = json.dumps({"product_id": "abc-123", "quantity": 5, "price_usd": 9.99})
BAD_OUTPUT_MISSING = json.dumps({"product_id": "abc-123"})   # missing quantity + price_usd
BAD_OUTPUT_SYNTAX  = '{"product_id": "abc-123", "quantity":}'  # invalid JSON


class MockRequesting:
    """Always approves interpretations; validates JSON + required fields."""
    def reset(self): pass

    def propose_contract(self, task_spec):
        return make_contract()

    def evaluate_interpretation(self, contract, interp, session_id):
        if not interp.can_execute:
            return False, "Can't execute", ErrorObject(
                error_code=ErrorCode.CAPABILITY_MISMATCH,
                description="Agent said no",
                correction_hint="Fix capability",
                session_id=session_id,
            )
        return True, "Looks good", None

    def verify_result(self, contract, raw_output, session_id):
        try:
            data = json.loads(raw_output)
            required = list(contract.output_schema.keys())
            if all(k in data for k in required):
                return True, None
        except (json.JSONDecodeError, Exception):
            pass
        return False, ErrorObject(
            error_code=ErrorCode.MISSING_FIELD,
            description="Validation failed",
            correction_hint="Include all required fields",
            session_id=session_id,
        )

    def propose_contract_revision(self, contract, error, session_id):
        return Contract(
            task_description=contract.task_description,
            output_schema=contract.output_schema,
            success_criteria=contract.success_criteria,
            available_tools=contract.available_tools,
            constraints=contract.constraints + ["All fields must be non-null"],
            revision=contract.revision + 1,
            parent_revision=contract.revision,
        )


class MockResponding:
    """Returns outputs from a pre-set list in order."""
    def __init__(self, outputs: list[str]):
        self._outputs = outputs
        self._idx = 0

    def reset(self): self._idx = 0

    def interpret_contract(self, contract):
        return Interpretation(
            can_execute=True,
            understanding="I will generate the JSON",
            planned_approach="Construct all required fields",
        )

    def execute(self, contract, context=None):
        out = self._outputs[min(self._idx, len(self._outputs) - 1)]
        self._idx += 1
        return ExecutionResult(raw_output=out, tokens_used=100)

    def correct(self, contract, error, previous_output):
        out = self._outputs[min(self._idx, len(self._outputs) - 1)]
        self._idx += 1
        return ExecutionResult(raw_output=out, tokens_used=120)


def make_session(max_retries=3, noise=None, verbose=False):
    ccs = CentralContractStore()
    sid = ccs.create_session("test")
    session = ACPSession(
        session_id=sid,
        ccs=ccs,
        config=SessionConfig(max_retries=max_retries),
        noise_injector=noise,
        verbose=verbose,
    )
    return session, ccs, sid


# ══════════════════════════════════════════════════════════════════════════════
# FSM TESTS
# ══════════════════════════════════════════════════════════════════════════════

class TestFSM:

    def test_happy_path_transitions(self):
        """Full success path: INIT → NEGOTIATING → AGREED → EXECUTING → VERIFYING → COMMITTED"""
        fsm = SessionFSM("s1")
        assert fsm.state == SessionState.INIT

        path = [
            SessionState.NEGOTIATING,
            SessionState.AGREED,
            SessionState.EXECUTING,
            SessionState.VERIFYING,
            SessionState.COMMITTED,
        ]
        for target in path:
            fsm.transition(target)
            assert fsm.state == target

        assert fsm.state.is_terminal

    def test_negotiation_renegotiation_loop(self):
        """NEGOTIATING → NEGOTIATING is valid (renegotiation on REJECT)."""
        fsm = SessionFSM("s2")
        fsm.transition(SessionState.NEGOTIATING)
        fsm.transition(SessionState.NEGOTIATING)  # renegotiate
        fsm.transition(SessionState.NEGOTIATING)  # again
        fsm.transition(SessionState.AGREED)
        assert fsm.state == SessionState.AGREED

    def test_hold_resume_cycle(self):
        """EXECUTING → HOLD → EXECUTING is valid (liveness signal)."""
        fsm = SessionFSM("s3")
        fsm.transition(SessionState.NEGOTIATING)
        fsm.transition(SessionState.AGREED)
        fsm.transition(SessionState.EXECUTING)
        fsm.transition(SessionState.HOLD)
        fsm.transition(SessionState.EXECUTING)   # RESUME
        assert fsm.state == SessionState.EXECUTING

    def test_verifying_retry_loop(self):
        """VERIFYING → EXECUTING is valid (retry on failed verification)."""
        fsm = SessionFSM("s4")
        fsm.transition(SessionState.NEGOTIATING)
        fsm.transition(SessionState.AGREED)
        fsm.transition(SessionState.EXECUTING)
        fsm.transition(SessionState.VERIFYING)
        fsm.transition(SessionState.EXECUTING)   # retry
        fsm.transition(SessionState.VERIFYING)
        fsm.transition(SessionState.COMMITTED)
        assert fsm.state == SessionState.COMMITTED

    def test_abort_from_any_state(self):
        """ABORT can be reached from any non-terminal state."""
        abortable = [
            [SessionState.NEGOTIATING],
            [SessionState.NEGOTIATING, SessionState.AGREED],
            [SessionState.NEGOTIATING, SessionState.AGREED, SessionState.EXECUTING],
        ]
        for path in abortable:
            fsm = SessionFSM("abort-test")
            for s in path:
                fsm.transition(s)
            fsm.transition(SessionState.ABORTED)
            assert fsm.state == SessionState.ABORTED
            assert fsm.state.is_terminal

    def test_invalid_transition_raises(self):
        """Illegal transitions must raise InvalidTransitionError."""
        fsm = SessionFSM("bad")
        with pytest.raises(InvalidTransitionError):
            fsm.transition(SessionState.COMMITTED)   # INIT → COMMITTED invalid

    def test_no_transition_from_terminal(self):
        """Terminal states must reject all further transitions."""
        fsm = SessionFSM("terminal")
        for s in [SessionState.NEGOTIATING, SessionState.AGREED,
                  SessionState.EXECUTING, SessionState.VERIFYING,
                  SessionState.COMMITTED]:
            fsm.transition(s)
        with pytest.raises(RuntimeError):
            fsm.transition(SessionState.EXECUTING)

    def test_all_valid_transitions_accepted(self):
        """Every pair in VALID_TRANSITIONS must be accepted by can_transition."""
        for from_state, to_state in VALID_TRANSITIONS:
            fsm = SessionFSM("check")
            fsm.state = from_state
            assert fsm.can_transition(to_state), (
                f"Expected {from_state} → {to_state} to be valid"
            )

    def test_history_recorded(self):
        """FSM must record a history entry for every transition."""
        fsm = SessionFSM("hist")
        fsm.transition(SessionState.NEGOTIATING)
        fsm.transition(SessionState.AGREED)
        assert len(fsm.history) == 2
        assert fsm.history[0][1] == SessionState.INIT
        assert fsm.history[0][2] == SessionState.NEGOTIATING


# ══════════════════════════════════════════════════════════════════════════════
# CCS TESTS
# ══════════════════════════════════════════════════════════════════════════════

class TestCCS:

    def test_create_and_retrieve_session(self):
        ccs = CentralContractStore()
        sid = ccs.create_session("my_task")
        record = ccs.get(sid)
        assert record.task_name == "my_task"
        assert record.state == SessionState.INIT

    def test_set_and_get_contract(self):
        ccs = CentralContractStore()
        sid = ccs.create_session("t")
        c = make_contract()
        ccs.set_contract(sid, c, "initial")
        retrieved = ccs.get_current_contract(sid)
        assert retrieved.task_description == c.task_description

    def test_contract_revision_history(self):
        ccs = CentralContractStore()
        sid = ccs.create_session("t")
        c0 = make_contract(revision=0)
        c1 = make_contract(revision=1)
        ccs.set_contract(sid, c0, "initial")
        ccs.set_contract(sid, c1, "after rejection")
        history = ccs.get_revision_history(sid)
        assert len(history) == 2
        assert history[0].revision_number == 0
        assert history[1].revision_number == 1

    def test_state_transitions_persisted(self):
        ccs = CentralContractStore()
        sid = ccs.create_session("t")
        ccs.update_state(sid, SessionState.NEGOTIATING, "test")
        assert ccs.get(sid).state == SessionState.NEGOTIATING

    def test_commit_sets_terminal_state(self):
        ccs = CentralContractStore()
        sid = ccs.create_session("t")
        ccs.commit(sid)
        assert ccs.get(sid).state == SessionState.COMMITTED
        assert ccs.get(sid).committed_at is not None

    def test_abort_sets_terminal_state(self):
        ccs = CentralContractStore()
        sid = ccs.create_session("t")
        ccs.abort(sid, TerminationReason.RETRY_LIMIT_EXCEEDED, "too many retries")
        assert ccs.get(sid).state == SessionState.ABORTED

    def test_error_log_grows(self):
        ccs = CentralContractStore()
        sid = ccs.create_session("t")
        err = ErrorObject(
            error_code=ErrorCode.MISSING_FIELD,
            description="missing quantity",
            correction_hint="add it",
            session_id=sid,
        )
        assert ccs.error_count(sid) == 0
        ccs.log_error(sid, err)
        assert ccs.error_count(sid) == 1
        ccs.log_error(sid, err)
        assert ccs.error_count(sid) == 2

    def test_retry_counter(self):
        ccs = CentralContractStore()
        sid = ccs.create_session("t")
        assert ccs.increment_retry(sid) == 1
        assert ccs.increment_retry(sid) == 2
        assert ccs.increment_retry(sid) == 3

    def test_audit_trail_populated(self):
        ccs = CentralContractStore()
        sid = ccs.create_session("t")
        ccs.update_state(sid, SessionState.NEGOTIATING)
        trail = ccs.get_audit_trail(sid)
        events = [e.event for e in trail]
        assert "SESSION_CREATED" in events
        assert "STATE_CHANGE" in events

    def test_unknown_session_raises(self):
        ccs = CentralContractStore()
        with pytest.raises(KeyError):
            ccs.get("does-not-exist")


# ══════════════════════════════════════════════════════════════════════════════
# NOISE INJECTOR TESTS
# ══════════════════════════════════════════════════════════════════════════════

class TestNoiseInjector:

    def test_zero_rate_never_corrupts(self):
        inj = NoiseInjector(noise_rate=0.0, seed=0)
        for _ in range(20):
            out = inj.maybe_corrupt(GOOD_OUTPUT)
            assert out == GOOD_OUTPUT
            assert not inj.last_was_corrupted

    def test_full_rate_always_corrupts(self):
        inj = NoiseInjector(noise_rate=1.0, seed=0)
        for _ in range(10):
            inj.maybe_corrupt(GOOD_OUTPUT)
            assert inj.last_was_corrupted

    def test_missing_field_removes_key(self):
        inj = NoiseInjector(
            noise_rate=1.0,
            noise_types=[NoiseType.MISSING_FIELD],
            seed=7,
        )
        out = inj.maybe_corrupt(GOOD_OUTPUT, required_fields=["product_id", "quantity", "price_usd"])
        data = json.loads(out)
        assert len(data) < 3, "Expected a field to be removed"

    def test_syntax_error_produces_invalid_json(self):
        inj = NoiseInjector(
            noise_rate=1.0,
            noise_types=[NoiseType.SYNTAX_ERROR],
            seed=1,
        )
        out = inj.maybe_corrupt(GOOD_OUTPUT)
        with pytest.raises(json.JSONDecodeError):
            json.loads(out)

    def test_hallucinated_tool_replaces_name(self):
        payload = json.dumps({"tool": "fetch_user_profile", "user_id": "123"})
        inj = NoiseInjector(
            noise_rate=1.0,
            noise_types=[NoiseType.HALLUCINATED_TOOL],
            seed=5,
        )
        out = inj.maybe_corrupt(payload, available_tools=["fetch_user_profile"])
        assert "fetch_user_profile" not in out

    def test_truncation_shortens_output(self):
        inj = NoiseInjector(
            noise_rate=1.0,
            noise_types=[NoiseType.TRUNCATED_OUTPUT],
            seed=2,
        )
        out = inj.maybe_corrupt(GOOD_OUTPUT)
        assert len(out) < len(GOOD_OUTPUT)

    def test_stats_tracked(self):
        inj = NoiseInjector(noise_rate=0.5, seed=99)
        for _ in range(100):
            inj.maybe_corrupt(GOOD_OUTPUT)
        assert inj.stats["total_attempts"] == 100
        assert 0 < inj.stats["corruptions"] < 100  # not all, not none


# ══════════════════════════════════════════════════════════════════════════════
# SESSION LIFECYCLE TESTS
# ══════════════════════════════════════════════════════════════════════════════

class TestSessionLifecycle:
    """
    Tests the core ACP reliability guarantees using mock agents.

    These are the principal tests for the paper's claims:
      Principle 1 — state persisted in CCS across steps
      Principle 2 — ErrorObject issued on failure (session stays alive)
      Principle 3 — bounded retries, deterministic outcome
    """

    def test_clean_session_commits(self):
        """Principle 3: clean output should reach COMMITTED in one attempt."""
        session, ccs, sid = make_session()
        metrics = session.run(
            MockRequesting(),
            MockResponding([GOOD_OUTPUT]),
            {"name": "test", "goal": "test"},
        )
        assert metrics.success
        assert metrics.final_state == SessionState.COMMITTED
        assert metrics.retries == 0
        assert metrics.error_objects_issued == 0
        # CCS must reflect the terminal state
        assert ccs.get(sid).state == SessionState.COMMITTED

    def test_self_correction_after_one_failure(self):
        """
        Principle 2: one bad output → ErrorObject issued → correct output → COMMITTED.

        This is the core ACP recovery mechanism.  A stateless protocol would
        crash on the first failure; ACP recovers within the same session.
        """
        session, ccs, sid = make_session()
        metrics = session.run(
            MockRequesting(),
            MockResponding([BAD_OUTPUT_MISSING, GOOD_OUTPUT]),
            {"name": "test", "goal": "test"},
        )
        assert metrics.success
        assert metrics.retries == 1
        assert metrics.error_objects_issued == 1
        # CCS must have the error logged
        assert ccs.error_count(sid) == 1

    def test_self_correction_after_syntax_failure(self):
        """Syntax error → ErrorObject → correct output → COMMITTED."""
        session, ccs, sid = make_session()
        metrics = session.run(
            MockRequesting(),
            MockResponding([BAD_OUTPUT_SYNTAX, GOOD_OUTPUT]),
            {"name": "test", "goal": "test"},
        )
        assert metrics.success
        assert metrics.retries == 1

    def test_retry_limit_aborts(self):
        """
        Principle 3: retry limit exceeded → ABORTED (deterministic failure).

        The session must not loop forever — bounded retries are required.
        """
        session, ccs, sid = make_session(max_retries=2)
        always_bad = [BAD_OUTPUT_MISSING] * 10
        metrics = session.run(
            MockRequesting(),
            MockResponding(always_bad),
            {"name": "test", "goal": "test"},
        )
        assert not metrics.success
        assert metrics.final_state == SessionState.ABORTED
        assert metrics.retries >= 2
        assert ccs.get(sid).state == SessionState.ABORTED

    def test_state_persisted_in_ccs_at_each_step(self):
        """
        Principle 1: CCS must reflect current session state at all times.

        After COMMITTED the audit trail must show all intermediate states.
        """
        session, ccs, sid = make_session()
        session.run(
            MockRequesting(),
            MockResponding([GOOD_OUTPUT]),
            {"name": "test", "goal": "test"},
        )
        trail = ccs.get_audit_trail(sid)
        states_visited = [e.state_after for e in trail if e.event == "STATE_CHANGE"]
        # Must have passed through at least NEGOTIATING, AGREED, EXECUTING, VERIFYING
        assert SessionState.NEGOTIATING in states_visited
        assert SessionState.AGREED in states_visited
        assert SessionState.EXECUTING in states_visited
        assert SessionState.VERIFYING in states_visited
        assert SessionState.COMMITTED in states_visited

    def test_contract_revision_on_failure(self):
        """
        Principle 2 + 3: when a field-level error occurs, the contract must be
        revised (Contract Rev N+1) before the retry.
        """
        session, ccs, sid = make_session()
        session.run(
            MockRequesting(),
            MockResponding([BAD_OUTPUT_MISSING, GOOD_OUTPUT]),
            {"name": "test", "goal": "test"},
        )
        revisions = ccs.get_revision_history(sid)
        # At minimum: initial contract + one revision after failure
        assert len(revisions) >= 2

    def test_noise_injection_triggers_error_recovery(self):
        """
        Noise injection simulates real-world hallucinations.
        Even with ε=1.0 noise, the session must issue ErrorObjects (not crash).
        """
        noise = NoiseInjector(
            noise_rate=1.0,
            noise_types=[NoiseType.MISSING_FIELD],
            seed=42,
        )
        session, ccs, sid = make_session(max_retries=1, noise=noise)
        # Agent always produces good output, but noise always corrupts it
        metrics = session.run(
            MockRequesting(),
            MockResponding([GOOD_OUTPUT, GOOD_OUTPUT, GOOD_OUTPUT]),
            {"name": "test", "goal": "test"},
        )
        # Session should have issued ErrorObjects (not raised an exception)
        assert metrics.error_objects_issued > 0
        # With max_retries=1 and always-corrupted output, session aborts cleanly
        assert metrics.final_state in (SessionState.COMMITTED, SessionState.ABORTED)

    def test_multiple_independent_sessions_isolated(self):
        """CCS must isolate state between concurrent sessions."""
        ccs = CentralContractStore()

        sid1 = ccs.create_session("task1")
        sid2 = ccs.create_session("task2")

        c1 = make_contract(revision=0)
        c2 = make_contract(revision=5)
        ccs.set_contract(sid1, c1)
        ccs.set_contract(sid2, c2)

        assert ccs.get_current_contract(sid1).revision == 0
        assert ccs.get_current_contract(sid2).revision == 5

        ccs.commit(sid1)
        # sid2 must be unaffected
        assert ccs.get(sid2).state == SessionState.INIT

    def test_error_object_has_actionable_hint(self):
        """ErrorObjects must carry a non-empty correction_hint."""
        err = ErrorObject(
            error_code=ErrorCode.MISSING_FIELD,
            description="quantity field absent",
            correction_hint="Add 'quantity' as a positive integer",
            session_id="s1",
            offending_field="quantity",
            expected="integer > 0",
            received=None,
        )
        assert err.correction_hint != ""
        block = err.to_prompt_block()
        assert "MISSING_FIELD" in block
        assert "correction" in block.lower()

    def test_contract_prompt_block_contains_all_fields(self):
        """Contract.to_prompt_block() must render all spec fields."""
        c = make_contract()
        block = c.to_prompt_block()
        assert "product_id" in block
        assert "success_criteria" in block.lower() or "success criteria" in block.lower()
        assert "quantity must be > 0" in block
