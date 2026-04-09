"""
acp/logger.py

RunLogger — structured logging for all ACP/MCP test runs.

Creates a timestamped directory per run:
  logs/{run_type}/YYYYMMDD_HHMMSS_{label}/
    run.log    — full stdout capture (human-readable protocol trace)
    run.json   — structured: metadata + protocol events + LLM conversations + metrics

Run types:
  demo      — single ACP session
  scenario  — single named scenario (ACP + MCP)
  compare   — full multi-scenario ACP vs MCP comparison

Usage:
  with RunLogger("demo", "product_order_json_lm_studio") as logger:
      session = ACPSession(..., logger=logger)
      agent   = RequestingAgent(..., logger=logger)
      ...
"""

from __future__ import annotations

import json
import sys
import time
from datetime import datetime
from pathlib import Path
from typing import Any, Optional


# ──────────────────────────────────────────────────────────────────────────────
# Stdout tee
# ──────────────────────────────────────────────────────────────────────────────

class _Tee:
    """Writes to multiple streams simultaneously (stdout + log file)."""

    def __init__(self, *streams) -> None:
        self._streams = streams

    def write(self, data: str) -> int:
        for s in self._streams:
            s.write(data)
        return len(data)

    def flush(self) -> None:
        for s in self._streams:
            s.flush()

    def __getattr__(self, name: str):
        # Forward isatty(), encoding, etc. to the real stdout
        return getattr(self._streams[0], name)


# ──────────────────────────────────────────────────────────────────────────────
# RunLogger
# ──────────────────────────────────────────────────────────────────────────────

class RunLogger:
    """
    Captures one complete run (demo / scenario / compare) to disk.

    Installs a stdout tee so all print() output goes to both the terminal
    and run.log automatically.  Structured events (protocol transitions and
    raw LLM calls) accumulate in memory and are flushed to run.json on
    finalize() / __exit__.
    """

    def __init__(
        self,
        run_type: str,
        label: str,
        base_dir: str = "logs",
    ) -> None:
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_label = label.replace(" ", "_").replace("/", "-")
        self.run_dir = Path(base_dir) / run_type / f"{ts}_{safe_label}"
        self.run_dir.mkdir(parents=True, exist_ok=True)

        self._log_path = self.run_dir / "run.log"
        self._json_path = self.run_dir / "run.json"

        # Open log file (line-buffered so it's readable while the run is live)
        self._log_file = open(self._log_path, "w", encoding="utf-8", buffering=1)

        self._events: list[dict] = []
        self._session_data: dict[str, dict] = {}
        self._metadata: dict[str, Any] = {
            "run_type": run_type,
            "label": label,
            "started_at": datetime.now().isoformat(),
        }
        self._aggregate_results: Optional[list] = None
        self._finalized: bool = False

        # Tee: all print() output goes to terminal + log file
        self._original_stdout = sys.stdout
        sys.stdout = _Tee(sys.__stdout__, self._log_file)

    # ── Metadata ──────────────────────────────────────────────────────────────

    def set_metadata(self, **kwargs: Any) -> None:
        """Record run-level metadata (backend, model, noise_rate, scenario, etc.)."""
        self._metadata.update(kwargs)

    # ── Protocol event (emitted by ACPSession._log and MCPSession) ────────────

    def protocol_event(
        self,
        session_id: str,
        event: str,
        detail: str = "",
    ) -> None:
        self._events.append({
            "type": "protocol",
            "ts": time.time(),
            "session_id": session_id,
            "event": event,
            "detail": detail,
        })

    # ── LLM call (emitted by BaseAgent._call and MCPSession._call) ────────────

    def llm_call(
        self,
        agent_name: str,
        label: str,
        system: str,
        messages: list[dict],
        response: str,
        tokens: int,
        session_id: Optional[str] = None,
    ) -> None:
        self._events.append({
            "type": "llm_call",
            "ts": time.time(),
            "session_id": session_id,
            "agent": agent_name,
            "label": label,
            "system": system,
            "messages": messages,
            "response": response,
            "tokens": tokens,
        })

    # ── Stage analysis event (emitted by ACPSession at each evaluation step) ──

    def analysis_event(
        self,
        session_id: str,
        stage: str,
        agent: str,
        content: Any,
        decision: Optional[str] = None,
        detail: str = "",
    ) -> None:
        """
        Record a structured analysis/evaluation at a specific protocol stage.

        stage   — e.g. "interpret_contract", "evaluate_interpretation",
                  "agent_output", "noise_injection", "verify_result"
        agent   — which agent produced the content
        content — the raw agent output or evaluation dict
        decision — e.g. "APPROVE", "REJECT", "PASS", "FAIL", "CORRUPTED"
        """
        self._events.append({
            "type": "analysis",
            "ts": time.time(),
            "session_id": session_id,
            "stage": stage,
            "agent": agent,
            "content": content,
            "decision": decision,
            "detail": detail,
        })

    # ── Session completion (emitted by ACPSession._finalize) ──────────────────

    def session_complete(
        self,
        session_id: str,
        metrics: dict,
        audit_trail: Optional[list] = None,
    ) -> None:
        self._session_data[session_id] = {
            "metrics": metrics,
            "audit_trail": audit_trail or [],
        }

    # ── Finalization ──────────────────────────────────────────────────────────

    def set_aggregate_results(self, results: list) -> None:
        """Store aggregate results (compare mode) to be written in finalize()."""
        self._aggregate_results = results

    def finalize(self, aggregate_results: Optional[list] = None) -> Path:
        """
        Write run.json and restore stdout.  Returns the run directory path.
        Safe to call multiple times — only the first call does work.

        aggregate_results — for compare runs: list of AggregateResult dicts.
        """
        if self._finalized:
            return self.run_dir

        if aggregate_results is not None:
            self._aggregate_results = aggregate_results

        self._metadata["finished_at"] = datetime.now().isoformat()

        data: dict[str, Any] = {
            "metadata": self._metadata,
            "events": self._events,
            "sessions": self._session_data,
        }
        if self._aggregate_results is not None:
            data["aggregate_results"] = self._aggregate_results

        with open(self._json_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, default=_json_default)

        # Restore stdout before printing the summary so it lands on the terminal
        sys.stdout = self._original_stdout
        self._log_file.close()
        self._finalized = True

        print(f"\nLogs saved → {self.run_dir}/")
        print(f"  run.log  : {self._log_path}")
        print(f"  run.json : {self._json_path}")
        return self.run_dir

    # ── Context manager ───────────────────────────────────────────────────────

    def __enter__(self) -> "RunLogger":
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        # Always finalize so stdout is restored even on exception
        try:
            self.finalize()
        except Exception:
            sys.stdout = self._original_stdout
            self._log_file.close()


# ──────────────────────────────────────────────────────────────────────────────
# JSON serialization helper
# ──────────────────────────────────────────────────────────────────────────────

def _json_default(obj: Any) -> Any:
    """Fallback JSON serializer: Enum → .value, dataclass → dict, else str."""
    from enum import Enum
    import dataclasses

    if isinstance(obj, Enum):
        return obj.value
    if dataclasses.is_dataclass(obj) and not isinstance(obj, type):
        return dataclasses.asdict(obj)
    return str(obj)
