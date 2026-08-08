"""
acp/ccs.py

Central Contract Store (CCS) — Section 4.4 of the paper.

The CCS is the authoritative state repository for all active sessions.
It functions as a logical repository responsible for persisting:
  (i)   the current contract specification
  (ii)  its revision history
  (iii) agreement and validation states
  (iv)  cached contextual artifacts generated during execution

Because session state is externalized into the CCS, multiple sessions may be
executed concurrently across different agent pairs.  The server (protocol layer)
is responsible for isolating session caches and routing updates to the correct
session context.

In this proof-of-concept, the CCS is an in-memory singleton.  In production
it would be backed by a persistent store (Redis, Postgres, etc.).
"""

from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field
from threading import Lock
from typing import Any, Optional

from acp.primitives import (
    AgentRole,
    AuditEntry,
    Contract,
    ContractRevision,
    ErrorObject,
    ExecutionResult,
    SessionState,
    TerminationReason,
)
from acp.commitment import CommitmentCertificate


@dataclass
class SessionRecord:
    """
    A single session's complete state, stored in the CCS.

    Mirrors the four categories the paper names for the CCS:
      current_contract    → (i)  current contract specification
      revisions           → (ii) revision history
      state               → (iii) agreement / validation state
      execution_cache     → (iv) cached contextual artifacts
    """
    session_id: str
    task_name: str
    state: SessionState = SessionState.INIT
    current_contract: Optional[Contract] = None
    revisions: list[ContractRevision] = field(default_factory=list)
    execution_cache: dict[str, Any] = field(default_factory=dict)
    error_log: list[ErrorObject] = field(default_factory=list)
    result_history: list[ExecutionResult] = field(default_factory=list)
    audit_trail: list[AuditEntry] = field(default_factory=list)
    retry_count: int = 0
    negotiation_rounds: int = 0
    created_at: float = field(default_factory=time.time)
    committed_at: Optional[float] = None
    aborted_at: Optional[float] = None
    termination_reason: Optional[TerminationReason] = None
    commitment_certificate: Optional[CommitmentCertificate] = None


class CentralContractStore:
    """
    Thread-safe in-memory Central Contract Store.

    All protocol-managed state for every active session lives here.
    The CCS never loses state due to an individual agent's context window
    limitations — this is the key invariant that enables session recovery.
    """

    def __init__(self) -> None:
        self._sessions: dict[str, SessionRecord] = {}
        self._lock = Lock()

    # ── Session Lifecycle ────────────────────────────────────────────────────

    def create_session(self, task_name: str) -> str:
        """
        Create a new session and return its SessionID.
        The protocol issues this ID during the HELLO handshake.
        """
        session_id = str(uuid.uuid4())[:12]
        record = SessionRecord(session_id=session_id, task_name=task_name)
        with self._lock:
            self._sessions[session_id] = record
        self._audit(session_id, "SESSION_CREATED", SessionState.INIT, SessionState.INIT,
                    f"Task: {task_name}")
        return session_id

    def get(self, session_id: str) -> SessionRecord:
        """Retrieve a session record. Raises KeyError if not found."""
        with self._lock:
            if session_id not in self._sessions:
                raise KeyError(f"No session found with ID '{session_id}'")
            return self._sessions[session_id]

    def update_state(
        self,
        session_id: str,
        new_state: SessionState,
        detail: str = "",
    ) -> None:
        """Persist a state transition. Called by the protocol after the FSM moves."""
        with self._lock:
            record = self._sessions[session_id]
            old_state = record.state
            record.state = new_state

            if new_state == SessionState.COMMITTED:
                record.committed_at = time.time()
            elif new_state == SessionState.ABORTED:
                record.aborted_at = time.time()

        self._audit(session_id, "STATE_CHANGE", old_state, new_state, detail)

    # ── Contract Management ──────────────────────────────────────────────────

    def set_contract(
        self,
        session_id: str,
        contract: Contract,
        reason: str = "initial",
        issued_by: AgentRole = AgentRole.REQUESTING,
    ) -> ContractRevision:
        """
        Store a contract (initial or revised) in the CCS.

        Returns the ContractRevision record so the protocol can log it.
        Once a contract is set, it becomes the authoritative specification
        for the session — immutable until the next call to set_contract.
        """
        with self._lock:
            record = self._sessions[session_id]
            revision = ContractRevision(
                revision_number=contract.revision,
                contract=contract,
                reason=reason,
                issued_by=issued_by,
            )
            record.current_contract = contract
            record.revisions.append(revision)

        self._audit(
            session_id,
            "CONTRACT_SET",
            self._sessions[session_id].state,
            self._sessions[session_id].state,
            f"Rev {contract.revision}: {reason}",
        )
        return revision

    def get_current_contract(self, session_id: str) -> Contract:
        """Return the active contract for a session."""
        with self._lock:
            record = self._sessions[session_id]
            if record.current_contract is None:
                raise ValueError(f"No contract set for session '{session_id}'")
            return record.current_contract

    def get_revision_history(self, session_id: str) -> list[ContractRevision]:
        """Return the full contract revision history for a session."""
        with self._lock:
            return list(self._sessions[session_id].revisions)

    # ── Error Tracking ───────────────────────────────────────────────────────

    def log_error(self, session_id: str, error: ErrorObject) -> None:
        """Record an ErrorObject issued during the session."""
        with self._lock:
            self._sessions[session_id].error_log.append(error)
        self._audit(
            session_id,
            "ERROR_ISSUED",
            self._sessions[session_id].state,
            self._sessions[session_id].state,
            f"{error.error_code.value}: {error.description[:80]}",
        )

    def error_count(self, session_id: str) -> int:
        with self._lock:
            return len(self._sessions[session_id].error_log)

    # ── Execution Cache ──────────────────────────────────────────────────────

    def cache_result(self, session_id: str, result: ExecutionResult) -> None:
        """Cache an execution result (may be intermediate or final)."""
        with self._lock:
            self._sessions[session_id].result_history.append(result)

    def cache_context(self, session_id: str, key: str, value: Any) -> None:
        """Cache arbitrary context artifacts (reasoning traces, tool outputs, etc.)."""
        with self._lock:
            self._sessions[session_id].execution_cache[key] = value

    # ── Commitment Certificates ─────────────────────────────────────────────

    def set_commitment_certificate(
        self, session_id: str, certificate: CommitmentCertificate
    ) -> None:
        """Persist the certificate that authorizes a verified commitment."""
        if certificate.session_id != session_id:
            raise ValueError("Certificate session_id does not match CCS session")
        with self._lock:
            record = self._sessions[session_id]
            if record.commitment_certificate is not None:
                raise ValueError("Session already has a commitment certificate")
            record.commitment_certificate = certificate
        self._audit(
            session_id,
            "COMMITMENT_CERTIFICATE_SET",
            self._sessions[session_id].state,
            self._sessions[session_id].state,
            certificate.certificate_hash,
        )

    def get_commitment_certificate(
        self, session_id: str
    ) -> Optional[CommitmentCertificate]:
        """Return the certificate, if this session has produced one."""
        with self._lock:
            return self._sessions[session_id].commitment_certificate

    # ── Retry Tracking ───────────────────────────────────────────────────────

    def increment_retry(self, session_id: str) -> int:
        """Increment and return the retry counter."""
        with self._lock:
            self._sessions[session_id].retry_count += 1
            return self._sessions[session_id].retry_count

    def increment_negotiation(self, session_id: str) -> int:
        """Increment and return the negotiation round counter."""
        with self._lock:
            self._sessions[session_id].negotiation_rounds += 1
            return self._sessions[session_id].negotiation_rounds

    # ── Terminal State ───────────────────────────────────────────────────────

    def commit(self, session_id: str) -> None:
        self.update_state(session_id, SessionState.COMMITTED, "Contract satisfied")
        with self._lock:
            self._sessions[session_id].termination_reason = TerminationReason.CONTRACT_SATISFIED

    def abort(self, session_id: str, reason: TerminationReason, detail: str = "") -> None:
        self.update_state(session_id, SessionState.ABORTED, detail)
        with self._lock:
            self._sessions[session_id].termination_reason = reason

    # ── Audit Trail ─────────────────────────────────────────────────────────

    def _audit(
        self,
        session_id: str,
        event: str,
        state_before: SessionState,
        state_after: SessionState,
        detail: str = "",
    ) -> None:
        """Internal: append an immutable audit entry."""
        entry = AuditEntry(
            timestamp=time.time(),
            session_id=session_id,
            event=event,
            state_before=state_before,
            state_after=state_after,
            detail=detail,
        )
        with self._lock:
            if session_id in self._sessions:
                self._sessions[session_id].audit_trail.append(entry)

    def get_audit_trail(self, session_id: str) -> list[AuditEntry]:
        with self._lock:
            return list(self._sessions[session_id].audit_trail)

    # ── Inspection ───────────────────────────────────────────────────────────

    def active_sessions(self) -> list[str]:
        with self._lock:
            return [
                sid for sid, rec in self._sessions.items()
                if not rec.state.is_terminal
            ]

    def all_sessions(self) -> list[SessionRecord]:
        with self._lock:
            return list(self._sessions.values())

    def session_count(self) -> int:
        with self._lock:
            return len(self._sessions)
