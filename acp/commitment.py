"""Commitment certificates for verified ACP results.

This module deliberately implements certificates, not zero-knowledge proofs.
A certificate binds a result to the exact contract, verifier, inputs, and
execution trace used to accept it. A future proof backend may replace the
certificate payload while preserving this boundary.
"""

from __future__ import annotations

import hashlib
import json
import time
from dataclasses import asdict, dataclass, field
from typing import Any, Mapping


def canonical_json(value: Any) -> str:
    """Return deterministic JSON suitable for hashing and signing."""
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def content_hash(value: Any) -> str:
    """Hash a JSON-compatible value using SHA-256."""
    return "sha256:" + hashlib.sha256(canonical_json(value).encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class VerifierBinding:
    """Identity of the verifier and the assumptions under which it ran."""

    verifier_id: str
    verifier_version: str
    verifier_hash: str
    assumptions: tuple[str, ...] = ()


@dataclass(frozen=True)
class CommitmentCertificate:
    """A replayable, tamper-evident record of a verified commitment.

    The certificate is only as sound as the bound verifier and its assumptions.
    `proof` is intentionally opaque so a replay certificate can later carry a
    Lean proof term, a zk-SNARK, or a simpler signed execution receipt.
    """

    session_id: str
    contract_hash: str
    output_hash: str
    verifier: VerifierBinding
    trace_hash: str
    verdict: str = "PASS"
    proof: Any = None
    certificate_version: str = "0.1"
    issued_at: float = field(default_factory=time.time)

    def __post_init__(self) -> None:
        if self.verdict != "PASS":
            raise ValueError("A commitment certificate can only certify PASS")
        if not self.session_id or not self.contract_hash or not self.output_hash:
            raise ValueError("session_id, contract_hash, and output_hash are required")
        if not self.trace_hash:
            raise ValueError("trace_hash is required for replay binding")

    def unsigned_payload(self) -> dict[str, Any]:
        payload = asdict(self)
        payload.pop("issued_at", None)
        return payload

    @property
    def certificate_hash(self) -> str:
        """Stable identity for the certificate contents."""
        return content_hash(self.unsigned_payload())

    def to_dict(self) -> dict[str, Any]:
        return asdict(self) | {"certificate_hash": self.certificate_hash}


def build_commitment_certificate(
    *,
    session_id: str,
    contract: Mapping[str, Any],
    output: Any,
    verifier: VerifierBinding,
    trace: Any,
    proof: Any = None,
) -> CommitmentCertificate:
    """Create a certificate binding all inputs needed for independent replay."""
    return CommitmentCertificate(
        session_id=session_id,
        contract_hash=content_hash(contract),
        output_hash=content_hash(output),
        verifier=verifier,
        trace_hash=content_hash(trace),
        proof=proof,
    )

