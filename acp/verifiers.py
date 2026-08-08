"""Local registry for versioned, content-addressed ACP verifiers.

The registry is intentionally local and deterministic. It does not claim that a
verifier is trustworthy; it makes the verifier identity and assumptions
explicit so a commitment can be replayed or checked by another implementation.
"""

from __future__ import annotations

import inspect
from dataclasses import dataclass
from typing import Any, Callable, Iterable, Optional

from acp.commitment import VerifierBinding, content_hash


VerifierFn = Callable[[Any], Any]


class VerifierNotFoundError(KeyError):
    """Raised when a certificate references an unregistered verifier."""


@dataclass(frozen=True)
class VerifierSpec:
    """A registered verifier and the metadata needed to bind its execution."""

    verifier_id: str
    version: str
    verifier_hash: str
    assumptions: tuple[str, ...]
    function: VerifierFn

    def binding(self) -> VerifierBinding:
        return VerifierBinding(
            verifier_id=self.verifier_id,
            verifier_version=self.version,
            verifier_hash=self.verifier_hash,
            assumptions=self.assumptions,
        )


def _function_fingerprint(function: VerifierFn) -> str:
    """Return a stable-enough source fingerprint for local registration.

    Deployments should register a build artifact or container digest instead.
    This fallback is useful for the current Python implementation and makes
    the limitation explicit in the resulting hash metadata.
    """
    try:
        source = inspect.getsource(function)
    except (OSError, TypeError):
        source = f"{function.__module__}:{function.__qualname__}"
    return content_hash({"module": function.__module__, "qualname": function.__qualname__, "source": source})


class VerifierRegistry:
    """In-process registry for verifier functions.

    Registration is immutable by default: registering the same ID and version
    with different code raises rather than silently changing certificate
    semantics. A new implementation must receive a new version.
    """

    def __init__(self) -> None:
        self._specs: dict[tuple[str, str], VerifierSpec] = {}

    def register(
        self,
        verifier_id: str,
        version: str,
        function: VerifierFn,
        assumptions: Iterable[str] = (),
        verifier_hash: Optional[str] = None,
    ) -> VerifierSpec:
        if not verifier_id or not version:
            raise ValueError("verifier_id and version are required")
        if not callable(function):
            raise TypeError("function must be callable")

        assumptions_tuple = tuple(assumptions)
        resolved_hash = verifier_hash or _function_fingerprint(function)
        spec = VerifierSpec(
            verifier_id=verifier_id,
            version=version,
            verifier_hash=resolved_hash,
            assumptions=assumptions_tuple,
            function=function,
        )
        key = (verifier_id, version)
        previous = self._specs.get(key)
        if previous is not None and previous.verifier_hash != spec.verifier_hash:
            raise ValueError(
                f"Verifier {verifier_id}@{version} is already registered with a different hash; "
                "register the changed implementation under a new version"
            )
        self._specs[key] = spec
        return spec

    def get(self, verifier_id: str, version: str) -> VerifierSpec:
        try:
            return self._specs[(verifier_id, version)]
        except KeyError as exc:
            raise VerifierNotFoundError(f"Unknown verifier: {verifier_id}@{version}") from exc

    def binding(self, verifier_id: str, version: str) -> VerifierBinding:
        return self.get(verifier_id, version).binding()

    def run(self, verifier_id: str, version: str, payload: Any) -> tuple[bool, Optional[str]]:
        """Run a verifier and normalize bool or ``(bool, detail)`` results."""
        result = self.get(verifier_id, version).function(payload)
        if isinstance(result, tuple):
            if len(result) != 2 or not isinstance(result[0], bool):
                raise TypeError("Verifier tuple result must be (bool, detail)")
            return result[0], None if result[1] is None else str(result[1])
        if isinstance(result, bool):
            return result, None
        raise TypeError("Verifier must return bool or (bool, detail)")

    def __len__(self) -> int:
        return len(self._specs)

