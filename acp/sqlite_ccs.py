"""SQLite-backed Central Contract Store.

This is the first durable CCS implementation. It preserves the public methods
of :class:`CentralContractStore`, allowing ``ACPSession`` to switch stores
without changing protocol logic. The in-memory store remains the default.

SQLite is used as the development and single-worker durability tier. A
multi-process deployment will need a server database or a carefully designed
ownership/locking layer before claiming horizontal scalability.
"""

from __future__ import annotations

import json
import sqlite3
import threading
import time
from dataclasses import asdict
from pathlib import Path
from typing import Any, Optional

from acp.ccs import CentralContractStore, SessionRecord
from acp.commitment import CommitmentCertificate, VerifierBinding
from acp.primitives import (
    AgentRole,
    AuditEntry,
    Contract,
    ContractRevision,
    ErrorCode,
    ErrorObject,
    ExecutionResult,
    SessionState,
    TerminationReason,
)


def _json_default(value: Any) -> Any:
    if hasattr(value, "value"):
        return value.value
    raise TypeError(f"Not JSON serializable: {type(value).__name__}")


def _record_payload(record: SessionRecord) -> str:
    """Serialize all CCS state except the append-only event projection."""
    return json.dumps(asdict(record), default=_json_default, sort_keys=True)


def _contract(data: dict[str, Any]) -> Contract:
    return Contract(**data)


def _record_from_payload(payload: str) -> SessionRecord:
    data = json.loads(payload)
    current = data.get("current_contract")
    revisions = [
        ContractRevision(
            revision_number=item["revision_number"],
            contract=_contract(item["contract"]),
            reason=item["reason"],
            issued_by=AgentRole(item["issued_by"]),
            timestamp=item["timestamp"],
        )
        for item in data.get("revisions", [])
    ]
    errors = [
        ErrorObject(
            error_code=ErrorCode(item["error_code"]),
            description=item["description"],
            correction_hint=item["correction_hint"],
            session_id=item["session_id"],
            offending_field=item.get("offending_field"),
            expected=item.get("expected"),
            received=item.get("received"),
            timestamp=item["timestamp"],
        )
        for item in data.get("error_log", [])
    ]
    results = [ExecutionResult(**item) for item in data.get("result_history", [])]
    audit = [
        AuditEntry(
            timestamp=item["timestamp"],
            session_id=item["session_id"],
            event=item["event"],
            state_before=SessionState(item["state_before"]),
            state_after=SessionState(item["state_after"]),
            detail=item.get("detail", ""),
        )
        for item in data.get("audit_trail", [])
    ]
    certificate_data = data.get("commitment_certificate")
    certificate = None
    if certificate_data is not None:
        verifier_data = certificate_data.pop("verifier")
        certificate = CommitmentCertificate(
            **certificate_data,
            verifier=VerifierBinding(
                verifier_id=verifier_data["verifier_id"],
                verifier_version=verifier_data["verifier_version"],
                verifier_hash=verifier_data["verifier_hash"],
                assumptions=tuple(verifier_data.get("assumptions", [])),
            ),
        )
    return SessionRecord(
        session_id=data["session_id"],
        task_name=data["task_name"],
        state=SessionState(data["state"]),
        current_contract=_contract(current) if current else None,
        revisions=revisions,
        execution_cache=data.get("execution_cache", {}),
        error_log=errors,
        result_history=results,
        audit_trail=audit,
        retry_count=data.get("retry_count", 0),
        negotiation_rounds=data.get("negotiation_rounds", 0),
        created_at=data["created_at"],
        committed_at=data.get("committed_at"),
        aborted_at=data.get("aborted_at"),
        termination_reason=(
            TerminationReason(data["termination_reason"])
            if data.get("termination_reason")
            else None
        ),
        commitment_certificate=certificate,
    )


class SQLiteContractStore(CentralContractStore):
    """Durable CCS backed by a SQLite database file."""

    def __init__(self, path: str | Path) -> None:
        super().__init__()
        self.path = str(path)
        self._db_lock = threading.RLock()
        self._db = sqlite3.connect(self.path, check_same_thread=False)
        self._db.execute("PRAGMA journal_mode=WAL")
        self._db.execute(
            """CREATE TABLE IF NOT EXISTS ccs_sessions (
                session_id TEXT PRIMARY KEY,
                task_name TEXT NOT NULL,
                state TEXT NOT NULL,
                payload TEXT NOT NULL,
                updated_at REAL NOT NULL
            )"""
        )
        self._db.execute(
            """CREATE TABLE IF NOT EXISTS ccs_events (
                event_id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT NOT NULL,
                timestamp REAL NOT NULL,
                event TEXT NOT NULL,
                state_before TEXT NOT NULL,
                state_after TEXT NOT NULL,
                detail TEXT NOT NULL
            )"""
        )
        self._db.commit()
        self._load_sessions()

    def _load_sessions(self) -> None:
        with self._db_lock:
            rows = self._db.execute(
                "SELECT payload FROM ccs_sessions ORDER BY session_id"
            ).fetchall()
        with self._lock:
            for (payload,) in rows:
                record = _record_from_payload(payload)
                self._sessions[record.session_id] = record

    def _persist(self, session_id: str) -> None:
        record = self.get(session_id)
        with self._db_lock:
            self._db.execute(
                """INSERT INTO ccs_sessions(session_id, task_name, state, payload, updated_at)
                   VALUES (?, ?, ?, ?, ?)
                   ON CONFLICT(session_id) DO UPDATE SET
                     task_name=excluded.task_name,
                     state=excluded.state,
                     payload=excluded.payload,
                     updated_at=excluded.updated_at""",
                (
                    record.session_id,
                    record.task_name,
                    record.state.value,
                    _record_payload(record),
                    time.time(),
                ),
            )
            self._db.commit()

    def _audit(self, session_id, event, state_before, state_after, detail=""):
        super()._audit(session_id, event, state_before, state_after, detail)
        with self._db_lock:
            self._db.execute(
                """INSERT INTO ccs_events
                   (session_id, timestamp, event, state_before, state_after, detail)
                   VALUES (?, ?, ?, ?, ?, ?)""",
                (session_id, time.time(), event, state_before.value, state_after.value, detail),
            )
            self._db.commit()

    def create_session(self, task_name: str) -> str:
        session_id = super().create_session(task_name)
        self._persist(session_id)
        return session_id

    def update_state(self, session_id, new_state, detail="") -> None:
        super().update_state(session_id, new_state, detail)
        self._persist(session_id)

    def set_contract(self, session_id, contract, reason="initial", issued_by=AgentRole.REQUESTING):
        revision = super().set_contract(session_id, contract, reason, issued_by)
        self._persist(session_id)
        return revision

    def log_error(self, session_id, error) -> None:
        super().log_error(session_id, error)
        self._persist(session_id)

    def cache_result(self, session_id, result) -> None:
        super().cache_result(session_id, result)
        self._persist(session_id)

    def cache_context(self, session_id, key, value) -> None:
        super().cache_context(session_id, key, value)
        self._persist(session_id)

    def set_commitment_certificate(self, session_id, certificate) -> None:
        super().set_commitment_certificate(session_id, certificate)
        self._persist(session_id)

    def increment_retry(self, session_id) -> int:
        value = super().increment_retry(session_id)
        self._persist(session_id)
        return value

    def increment_negotiation(self, session_id) -> int:
        value = super().increment_negotiation(session_id)
        self._persist(session_id)
        return value

    def commit(self, session_id) -> None:
        super().commit(session_id)
        self._persist(session_id)

    def abort(self, session_id, reason, detail="") -> None:
        super().abort(session_id, reason, detail)
        self._persist(session_id)

    def close(self) -> None:
        with self._db_lock:
            self._db.close()

    def __enter__(self) -> "SQLiteContractStore":
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        self.close()

