"""
ui/runner.py

SessionRunner — runs an ACPSession in a background thread with step-through control.

The SteppableACPSession subclass intercepts every _log / _log_output / _log_analysis
call and emits a StepEvent to a queue before optionally pausing, waiting for a
signal from the UI before continuing.

Usage:
    runner = SessionRunner()
    runner.start("product_order_json", noise_rate=0.2, backend=BackendConfig.anthropic())
    runner.next_step()               # advance one step (blocks until LLM returns)
    new_events = runner.drain_events()
"""

from __future__ import annotations

import queue
import sys
import threading
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Optional

sys.path.insert(0, str(Path(__file__).parent.parent))

from acp.agents.requesting import RequestingAgent
from acp.agents.responding import RespondingAgent
from acp.backend import BackendConfig
from acp.ccs import CentralContractStore
from acp.noise.injector import NoiseInjector
from acp.session import ACPSession, SessionConfig
from scenarios import DATA_TRANSFORM_TASK, PRODUCT_ORDER_TASK, USER_PROFILE_TASK


# ── Event dataclass ───────────────────────────────────────────────────────────

@dataclass
class StepEvent:
    """
    A single protocol event emitted by the session.

    kind     : 'protocol' | 'output' | 'analysis' | 'session_end' | 'error'
    event    : display label  e.g. 'CONTRACT ISSUED', 'VERIFY FAIL', 'OUTPUT'
    detail   : one-line summary (shown in log view)
    content  : full payload — raw agent text, eval dict, SessionMetrics, etc.
    fsm_state: SessionState value at the moment of this event
    step_num : monotonic counter across the session
    agent    : 'Planner' | 'Executor' | 'NoiseInjector' | '' (for protocol events)
    decision : 'APPROVE' | 'REJECT' | 'PASS' | 'FAIL' | 'CORRUPTED' | ''
    """
    kind: str
    event: str
    detail: str
    content: Any
    fsm_state: str
    step_num: int
    agent: str = ""
    decision: str = ""
    timestamp: float = field(default_factory=time.time)


# ── Steppable session ─────────────────────────────────────────────────────────

class SteppableACPSession(ACPSession):
    """
    ACPSession that emits every protocol event to a Queue and optionally pauses,
    waiting for a threading.Event signal from the UI before proceeding.

    Step-through model (post-hoc):
        thread executes step → emits event to queue → waits for step_event
        UI drains queue → shows event → user clicks Next Step → sets step_event
        thread wakes → executes next step → ...
    """

    def __init__(
        self,
        *args,
        event_queue: queue.Queue,
        step_event: threading.Event,
        step_mode: bool = True,
        **kwargs,
    ) -> None:
        super().__init__(*args, **kwargs)
        self._eq = event_queue
        self._se = step_event
        self._step_mode = step_mode
        self._step_num = 0

    def _pause(self) -> None:
        """Wait for the step signal if in step mode."""
        if self._step_mode:
            self._se.wait()
            self._se.clear()

    def _push(
        self,
        kind: str,
        event: str,
        detail: str,
        content: Any = None,
        agent: str = "",
        decision: str = "",
    ) -> None:
        self._step_num += 1
        try:
            fsm_state = self.fsm.state.value
        except Exception:
            fsm_state = "UNKNOWN"
        self._eq.put(StepEvent(
            kind=kind,
            event=event,
            detail=detail,
            content=content,
            fsm_state=fsm_state,
            step_num=self._step_num,
            agent=agent,
            decision=decision,
        ))
        self._pause()

    # Override the three logging hooks from ACPSession
    # (verbose=False + no logger means the super() calls do nothing — we are
    #  the sole output channel)

    def _log(self, event: str, detail: str = "") -> None:
        self._push("protocol", event, detail)

    def _log_output(self, stage: str, agent_name: str, raw_output: str) -> None:
        self._push(
            "output",
            "OUTPUT",
            raw_output[:120].replace("\n", " "),
            content=raw_output,
            agent=agent_name,
        )

    def _log_analysis(
        self,
        stage: str,
        agent_name: str,
        decision: str,
        detail: str,
        content: object = None,
    ) -> None:
        self._push(
            "analysis",
            "EVAL",
            detail,
            content=content,
            agent=agent_name,
            decision=decision,
        )


# ── Session runner ────────────────────────────────────────────────────────────

class SessionRunner:
    """
    Manages a SteppableACPSession running in a background daemon thread.

    Thread safety:
        - StepEvent queue is thread-safe (queue.Queue)
        - step_event (threading.Event) is thread-safe
        - all_events list is only written by drain_events() on the UI thread
    """

    SCENARIOS: dict[str, dict] = {
        "product_order_json": PRODUCT_ORDER_TASK,
        "user_profile_fetch": USER_PROFILE_TASK,
        "data_transform":     DATA_TRANSFORM_TASK,
    }

    SCENARIO_LABELS: dict[str, str] = {
        "product_order_json": "Product Order JSON",
        "user_profile_fetch": "User Profile Fetch",
        "data_transform":     "Data Transform",
    }

    def __init__(self) -> None:
        self._thread: Optional[threading.Thread] = None
        self._eq: queue.Queue = queue.Queue()
        self._se: threading.Event = threading.Event()
        self._step_mode: bool = True
        self._done: bool = True
        self.all_events: list[StepEvent] = []

    # ── Public state ──────────────────────────────────────────────────────────

    @property
    def is_running(self) -> bool:
        return self._thread is not None and self._thread.is_alive()

    @property
    def is_done(self) -> bool:
        return self._done

    @property
    def current_fsm_state(self) -> str:
        return self.all_events[-1].fsm_state if self.all_events else "INIT"

    @property
    def step_num(self) -> int:
        return self.all_events[-1].step_num if self.all_events else 0

    # ── Lifecycle ─────────────────────────────────────────────────────────────

    def start(
        self,
        scenario_name: str,
        noise_rate: float,
        backend: BackendConfig,
        step_mode: bool = True,
    ) -> None:
        """Start a new session in a background daemon thread."""
        # Abort any existing run
        self._se.set()
        if self._thread and self._thread.is_alive():
            self._thread.join(timeout=2.0)

        # Fresh state
        self._eq = queue.Queue()
        self._se = threading.Event()
        self._step_mode = step_mode
        self._done = False
        self.all_events = []

        scenario = self.SCENARIOS[scenario_name]

        def _run() -> None:
            try:
                requesting = RequestingAgent(backend=backend)
                responding = RespondingAgent(backend=backend)
                ccs = CentralContractStore()
                noise = NoiseInjector(noise_rate=noise_rate, seed=42)
                session_id = ccs.create_session(scenario["name"])

                session = SteppableACPSession(
                    session_id=session_id,
                    ccs=ccs,
                    config=SessionConfig(max_retries=3),
                    noise_injector=noise,
                    verbose=False,
                    logger=None,
                    event_queue=self._eq,
                    step_event=self._se,
                    step_mode=step_mode,
                )

                metrics = session.run(requesting, responding, scenario)

                self._eq.put(StepEvent(
                    kind="session_end",
                    event="SESSION END",
                    detail=(
                        f"{'COMMITTED ✓' if metrics.success else 'ABORTED ✗'} · "
                        f"steps={metrics.steps} · retries={metrics.retries} · "
                        f"tokens={metrics.tokens} · {metrics.duration_seconds:.1f}s"
                    ),
                    content=metrics,
                    fsm_state=session.fsm.state.value,
                    step_num=session._step_num + 1,
                ))
            except Exception as exc:
                import traceback
                self._eq.put(StepEvent(
                    kind="error",
                    event="INTERNAL ERROR",
                    detail=str(exc),
                    content=traceback.format_exc(),
                    fsm_state="UNKNOWN",
                    step_num=0,
                ))
            finally:
                self._done = True

        self._thread = threading.Thread(target=_run, daemon=True)
        self._thread.start()

    def next_step(self) -> None:
        """Signal the thread to execute the next step."""
        self._se.set()

    def run_all(self) -> None:
        """Disable step mode so the thread runs to completion without pausing."""
        self._step_mode = False
        self._se.set()

    def reset(self) -> None:
        """Abort the session and clear all accumulated state."""
        self._se.set()
        if self._thread and self._thread.is_alive():
            self._thread.join(timeout=1.5)
        self._done = True
        self.all_events = []
        # Drain queue
        try:
            while True:
                self._eq.get_nowait()
        except queue.Empty:
            pass

    def drain_events(self) -> list[StepEvent]:
        """
        Move all pending StepEvents from the queue into all_events.
        Returns only the newly drained events.
        Call this before reading all_events to ensure it's up to date.
        """
        new: list[StepEvent] = []
        while True:
            try:
                ev = self._eq.get_nowait()
                new.append(ev)
                self.all_events.append(ev)
            except queue.Empty:
                break
        return new
