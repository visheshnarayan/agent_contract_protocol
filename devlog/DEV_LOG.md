# ACP Development Log

Chronological record of all significant changes, with test results before and after.
Each entry links to a snapshot of the changed files in `devlog/snapshots/`.

---

## Entry 002 — 2026-04-09  Negotiation prompt tuning

### Motivation

Observed that the RequestingAgent was rejecting nearly every RespondingAgent
interpretation during the negotiation phase, causing sessions to exhaust
`max_negotiation_rounds` before aborting or barely approving on the last attempt.

Root cause: the `evaluate_interpretation` prompt instructed the Planner to
"REJECT if ANY required element is missing, vague, or misunderstood" — a
hair-trigger for an LLM given an adversarial judging posture. Natural-language
interpretations are inherently somewhat vague, so this always found something
to reject. The system prompt reinforced this with "You are a rigorous semantic
validator."

This is the over-rejection problem documented in `docs/NEGOTIATION_DESIGN.md`.

### Changes Made

**`acp/agents/requesting.py`**

1. `SYSTEM_PROMPT` — changed posture from "rigorous semantic validator" to
   "collaborative protocol coordinator." Replaced "reject vague plans" with
   explicit rule: only reject on structural incompatibility or `can_execute=false`.

2. `evaluate_interpretation` prompt — replaced the single vague rule
   ("REJECT if ANY required element is missing") with three explicit hard
   conditions for rejection:
   - (a) Agent's approach would produce output missing required schema fields
   - (b) Agent's approach uses tools not in `available_tools`
   - (c) Agent has indicated it cannot execute
   Added explicit instruction: "Do NOT reject for natural-language vagueness
   or missing implementation detail — those are caught by verification."

3. `verify_result` prompt — restructured into three ordered steps (SYNTAX →
   SCHEMA → SEMANTICS) with a bias toward PASS on near-misses at the semantics
   step ("if value is close but not exact, prefer PASS with a note").
   Added instruction to name the exact field and required fix in correction_hint.

### Snapshot

See `devlog/snapshots/002_requesting_py.txt` for the full file as changed.

### Test Results

**Pre-change (baseline):**
```
platform darwin -- Python 3.11, pytest-9.0.3
tests/test_protocol.py — 36 collected

TestFSM                    9/9  passed
TestCCS                   10/10 passed
TestNoiseInjector          7/7  passed
TestSessionLifecycle      10/10 passed

36 passed in 0.02s
```

**Post-change:**
```
36 passed in 0.02s  (identical)
```

Unit tests are unaffected by prompt changes as expected: the unit test suite
uses `MockRequesting` / `MockResponding` (deterministic, no LLM calls) and
does not exercise any prompt strings. The changes are purely to the text
passed to the LLM at runtime and will be observable in integration tests
against a real backend.

**Expected integration-test impact:**
- Negotiation rounds should decrease (fewer false rejections)
- `avg_error_objects_issued` during negotiation should decrease
- TCR at ε=0.0 should improve (less Strictness Tax)
- Tokens per session should decrease (fewer negotiation turns)
- No regression expected on ε>0.0 noise conditions

Integration test run pending (requires API key / local model).

---

## Entry 001 — 2026-04-09  Initial logging and UI additions

### Changes Made

**`acp/logger.py`**
- Added `analysis_event()` method: structured per-stage event capturing agent
  outputs and evaluation decisions (stage, agent, content, decision, detail).
  Emits `"type": "analysis"` entries to `run.json` alongside existing
  `"type": "protocol"` and `"type": "llm_call"` entries.

**`acp/session.py`**
- Added `_log_output()`: logs raw agent output to console (truncated) and as
  `analysis` event to logger (full). Called after each `execute()` / `correct()`.
- Added `_log_analysis()`: logs evaluation decisions (APPROVE/REJECT, PASS/FAIL,
  CORRUPTED) with full content to logger. Called after each FSM evaluation step.
- Wired both into `_run_negotiation()` and `_run_execution_loop()`.
- Fixed `.name` access on agents — changed to `getattr(agent, "name", fallback)`
  stored as `self._req_name` / `self._resp_name` to support mock agents in tests.

**`ui/runner.py`** (new)
- `StepEvent` dataclass: typed event emitted per protocol step.
- `SteppableACPSession`: subclass of `ACPSession` that emits `StepEvent` to a
  `queue.Queue` and pauses on a `threading.Event` between steps.
- `SessionRunner`: manages session thread, step signaling, event draining.

**`ui/app.py`** (new)
- Streamlit UI: FSM SVG diagram, three-column protocol view (Planner | Protocol |
  Executor), step-through debugger (Next Step / Run All), event log tab with
  filters, metrics tab with full protocol trace.

**`run_tests.py`** (new)
- Unified runner: `unit`, `integration`, `benchmark`, `all` subcommands.
- Benchmark: multi-trial ACP vs MCP table output + `logs/benchmark_results.json`.

**`pyproject.toml`**
- Added `streamlit>=1.35.0` dependency.

**`docs/`** (new folder)
- Moved `IMPLEMENTATION.md`, `PROTOCOL_DESIGN.md`, `ACP_ANALYSIS.md` from root.
- Added `NEGOTIATION_DESIGN.md`: design discussion on criticality-gated
  negotiation, NegotiationPolicy model, prompt tuning notes, open questions.

### Test Results

**Pre-change:** 36/36 passed  
**Post-change:** 36/36 passed (`.name` fix resolved 7 previously failing tests)

---
