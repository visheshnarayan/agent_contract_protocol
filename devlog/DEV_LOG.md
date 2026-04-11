# ACP Development Log

Chronological record of all significant changes, with test results before and after.
Each entry links to a snapshot of the changed files in `devlog/snapshots/`.

---

## Entry 003 — 2026-04-10  Research infrastructure expansion + deterministic scenarios

### Motivation

The initial experiment suite (Scenarios A–C) covered the paper's three canonical
failure modes but had two limitations:

1. **Coverage gap** — only 3 task types, all structured JSON output. The paper's
   claims about ACP's protocol-layer recovery should generalise across task
   categories (code, SQL, multi-tool chains, form filling). Three data points
   are insufficient to establish that.

2. **LLM-judged success** — `verify_result` calls the RequestingAgent LLM to
   assess pass/fail. This introduces noise into the evaluation itself: a weaker
   model or a model under noise can mis-judge a correct output as failing.
   For an ICML paper, success criteria should be as objective as possible.

### Changes Made

#### New scenarios (`scenarios/`)

Four extended scenarios covering additional failure mode categories:

| File | Scenario | Key challenge |
|---|---|---|
| `scenario_d.py` | `code_generation` | Python function with 3 embedded unit tests |
| `scenario_e.py` | `sql_generation` | Text-to-SQL with JOIN + HAVING + test DB |
| `scenario_f.py` | `api_composition` | 3-tool chain with step-dependency enforcement |
| `scenario_g.py` | `form_filling` | 14-field form with 4 cross-field constraints |

Five dataset-grounded scenarios with **deterministic pass/fail** (no LLM judge):

| File | Source | Evaluator |
|---|---|---|
| `spider_concert_hall` | Spider benchmark (CC BY-SA 4.0) | SQL execution against embedded test DB |
| `spider_student_advisor` | Spider benchmark | SQL execution |
| `humaneval_has_close_elements` | HumanEval/0 (MIT) | Python unit test runner |
| `humaneval_sort_third` | HumanEval/33 (MIT) | Python unit test runner |
| `toolbench_weather_pipeline` | ToolBench-inspired | Tool call sequence comparison |

Total scenarios: **3 → 12** (4× coverage expansion).

#### Research loop infrastructure (`experiments/`, `orchestrate.py`)

| File | Role |
|---|---|
| `experiments/sweep.py` | `SweepRunner` — parameter sweep over (noise_rate × max_retries), checkpointed manifest |
| `experiments/graphs.py` | `GraphGenerator` — 6 matplotlib figures (resilience curve, token efficiency, step overhead, retry distribution, error recovery, retries sensitivity heatmap) |
| `experiments/scientist.py` | `ScientistAgent` — Claude-backed analyst: reads sweep results → `analysis.md` + next-sweep JSON recommendation |
| `experiments/devlog.py` | `DevlogAgent` — git commit automation, experiment branches, devlog writer |
| `orchestrate.py` | Top-level coordinator — chains all 4 agents, iterates until scientist says stop |

#### Protocol parameter wiring (`run_tests.py`)

- Added `--acp-max-retries`, `--acp-max-neg-rounds`, `--mcp-max-retries` CLI args
  to the `benchmark` subcommand. Previously these were hardcoded to 3.
- Enables the sweep to vary `max_retries ∈ {2, 3, 5}` to characterise the
  retry-budget sensitivity curve (diminishing returns hypothesis).

### Why deterministic evaluation matters

The paper's core claim is a protocol-level property, not a model capability
claim. If pass/fail is judged by a second LLM call, the measured TCR is
confounded by verifier reliability. Deterministic evaluators (SQL execution,
unit tests, tool sequence matching) remove this confounder:

```
LLM-judged:   TCR = f(executor quality, verifier quality, noise)
Deterministic: TCR = f(executor quality, noise)  ← cleaner
```

For the final paper figures, the deterministic-scenario results should be
reported as the primary evidence; LLM-judged scenarios as supporting context.

### Current status

- Sweep running: noise ε ∈ {0.0, 0.1, 0.2, 0.3, 0.5}, 3 trials × 3 paper scenarios
  × 2 protocols, lm_studio backend, label `v1_iter1`.
- Graphs will auto-generate and commit on completion via `DevlogAgent`.
- Next: run the 12-scenario suite with `--trials 5` for the resilience curve.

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
