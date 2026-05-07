"""
acp/fsm.py

Session Lifecycle Finite State Machine (Figure 3 of paper).

The FSM is the enforcement mechanism of ACP.  No state transition is allowed
unless it appears in the VALID_TRANSITIONS table.  Attempting an illegal
transition raises InvalidTransitionError, which the protocol layer catches and
converts to an ErrorObject rather than crashing the session.

Transition table derived from Figure 3:

  INIT        → NEGOTIATING     (on HELLO accepted)
  NEGOTIATING → NEGOTIATING     (on REJECT — renegotiation loop)
  NEGOTIATING → AGREED          (on APPROVE)
  AGREED      → EXECUTING       (on BEGIN_TASK)
  EXECUTING   → HOLD            (on HOLD signal)
  HOLD        → EXECUTING       (on RESUME)
  EXECUTING   → VERIFYING       (on END_TASK / RESULT received)
  VERIFYING   → COMMITTED       (on verification PASS — within retry limit)
  VERIFYING   → EXECUTING       (on verification FAIL — retry < limit)
  VERIFYING   → ABORTED         (on retry >= limit OR explicit ABORT)
  Any         → ABORTED         (on ABORT message)
"""

from __future__ import annotations

from acp.primitives import SessionState


class InvalidTransitionError(Exception):
    """Raised when a state transition is not allowed by the FSM."""
    def __init__(self, from_state: SessionState, to_state: SessionState):
        self.from_state = from_state
        self.to_state = to_state
        super().__init__(
            f"Invalid ACP transition: {from_state.value} → {to_state.value}"
        )


# Every valid (from, to) pair in the FSM.
# Derived directly from Figure 3 in the paper.
VALID_TRANSITIONS: set[tuple[SessionState, SessionState]] = {
    # Handshake
    (SessionState.INIT,        SessionState.NEGOTIATING),

    # Negotiation phase (can loop on REJECT)
    (SessionState.NEGOTIATING, SessionState.NEGOTIATING),   # renegotiation
    (SessionState.NEGOTIATING, SessionState.AGREED),        # APPROVE

    # Execution phase
    (SessionState.AGREED,      SessionState.EXECUTING),     # BEGIN_TASK
    (SessionState.EXECUTING,   SessionState.HOLD),          # HOLD signal
    (SessionState.HOLD,        SessionState.EXECUTING),     # RESUME

    # Verification and retry loop
    (SessionState.EXECUTING,   SessionState.VERIFYING),     # END_TASK received
    (SessionState.VERIFYING,   SessionState.COMMITTED),     # pass, within limit
    (SessionState.VERIFYING,   SessionState.EXECUTING),     # fail, retry < limit
    (SessionState.VERIFYING,   SessionState.ABORTED),       # fail, retry >= limit

    # Abort from any non-terminal state
    (SessionState.INIT,        SessionState.ABORTED),
    (SessionState.NEGOTIATING, SessionState.ABORTED),
    (SessionState.AGREED,      SessionState.ABORTED),
    (SessionState.EXECUTING,   SessionState.ABORTED),
    (SessionState.HOLD,        SessionState.ABORTED),
    (SessionState.VERIFYING,   SessionState.ABORTED),
}


class SessionFSM:
    """
    Enforces the ACP session lifecycle.

    Usage:
        fsm = SessionFSM(session_id)
        fsm.transition(SessionState.NEGOTIATING)   # INIT → NEGOTIATING
        fsm.transition(SessionState.AGREED)        # NEGOTIATING → AGREED
        ...
    """

    def __init__(self, session_id: str) -> None:
        self.session_id = session_id
        self.state = SessionState.INIT
        self._history: list[tuple[float, SessionState, SessionState]] = []

    def transition(self, target: SessionState) -> SessionState:
        """
        Move to `target` state if the transition is valid.

        Raises:
            InvalidTransitionError — if (current, target) not in VALID_TRANSITIONS
            RuntimeError           — if the session is already in a terminal state
        """
        import time

        if self.state.is_terminal:
            raise RuntimeError(
                f"Session {self.session_id} is already in terminal state "
                f"{self.state.value}; cannot transition to {target.value}."
            )

        if (self.state, target) not in VALID_TRANSITIONS:
            raise InvalidTransitionError(self.state, target)

        previous = self.state
        self.state = target
        self._history.append((time.time(), previous, target))
        return self.state

    def can_transition(self, target: SessionState) -> bool:
        """Return True if the transition would be valid without executing it."""
        if self.state.is_terminal:
            return False
        return (self.state, target) in VALID_TRANSITIONS

    @property
    def history(self) -> list[tuple[float, SessionState, SessionState]]:
        """Immutable view of (timestamp, from, to) transition history."""
        return list(self._history)

    def __repr__(self) -> str:
        return f"SessionFSM(session={self.session_id}, state={self.state.value})"
