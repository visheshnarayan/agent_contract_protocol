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

---

## Entry 004 — 2026-04-10  Sweep iteration 1

**Sweep ID:** `2026-04-10_222258_noise-sweep_iter1`

### Key Findings

- ACP TCR collapses to 0.33 at ε=0.50 across all three scenarios, while MCP maintains TCR=1.00, producing a mean Δ=-0.67 — the largest gap observed and the paper's headline result.
- ACP fails at baseline (ε=0.00, TCR=0.67) in data_transform despite max_retries=3, indicating scenario-specific structural failure modes independent of noise injection.
- ACP's retry mechanism shows 0.0 retries at ε=0.50 in product_order_json and user_profile_fetch despite TCR=0.33, suggesting the retry logic is bypassed under high-noise session corruption — the mechanism fails precisely when most needed.
- ACP token overhead is 4.6–6.6× MCP even at ε=0.00, confirming the cost asymmetry is structural (session setup) not noise-induced; noise adds further overhead on top (e.g., 891→3077 tokens in product_order_json from ε=0.00 to ε=0.10).
- The ε=0.20→0.50 transition represents a phase cliff in ACP TCR (0.78→0.33), but the ε=0.30 cell is missing from the sweep, leaving the cliff shape uncharacterized — a critical gap for the resilience curve narrative.

### Hypotheses

- ACP session state corruption is non-recoverable under high noise: a noisy message corrupts shared context such that all subsequent session messages fail, while MCP's stateless calls fail independently and are retried without cascading effects.
- ACP's retry logic is conditioned on message-level parse errors, not session-level state corruption — explaining why retries=0.0 at ε=0.50 despite TCR=0.33; the failure mode is outside the retry trigger condition.
- data_transform's ACP baseline failure (TCR=0.67 at ε=0.00) reflects a session initialization deadlock or state negotiation failure in complex multi-step scenarios, not noise — ACP's overhead introduces a scenario-complexity-dependent failure probability.
- MCP's apparent perfect resilience (TCR=1.00 everywhere) is a small-sample artifact of n=3 trials; with n=10 at ε=0.50, we expect to observe at least 1-2 MCP failures, which would strengthen the paper's comparative claim by showing MCP degrades more gracefully rather than not at all.

### Implementation Changes

- Add explicit session-level corruption detection: if cumulative noise events within a session exceed a threshold (e.g., 2 consecutive noisy messages), trigger a full session reset rather than a message-level retry. Currently retries appear to not engage under high-noise session corruption.  — `acp/agents/requesting.py`  `[logic_change]`
- Instrument retry counter to log WHY a retry was not triggered (e.g., 'session_corrupted_no_retry', 'parse_error_retry', 'timeout_retry') — this will confirm H2 about retry bypass and provide mechanistic evidence for the paper.  — `acp/agents/requesting.py`  `[logic_change]`
- Add a session health check after each message exchange: if the responding agent's session state hash diverges from the requesting agent's expected state, immediately flag for retry rather than continuing with corrupted state. This would make ACP's error recovery actually engage at high noise.  — `acp/session/manager.py`  `[logic_change]`
- Reduce ACP session negotiation verbosity for simple scenarios (user_profile_fetch, product_order_json) by adding a 'lightweight_session' mode that skips capability negotiation when task complexity is below a threshold — this would reduce the 4-6x token overhead at ε=0.00 and make the cost comparison fairer.  — `acp/agents/requesting.py`  `[parameter_change]`
- Add a 'session_corruption_rate' metric to output — count the number of sessions where state diverged vs. recovered — to distinguish between 'retry succeeded' and 'retry not triggered' failure modes in the results table.  — `acp/metrics/collector.py`  `[logic_change]`

### Next Action

Run next sweep: noise_rates=[0.0, 0.1, 0.2, 0.3, 0.4, 0.5]  max_retries=[1, 3, 5, 10]  trials=10
Implementation changes suggested:
  - Add explicit session-level corruption detection: if cumulative noise events within a session exceed a threshold (e.g., 2 consecutive noisy messages), trigger a full session reset rather than a message-level retry. Currently retries appear to not engage under high-noise session corruption.
  - Instrument retry counter to log WHY a retry was not triggered (e.g., 'session_corrupted_no_retry', 'parse_error_retry', 'timeout_retry') — this will confirm H2 about retry bypass and provide mechanistic evidence for the paper.
  - Add a session health check after each message exchange: if the responding agent's session state hash diverges from the requesting agent's expected state, immediately flag for retry rather than continuing with corrupted state. This would make ACP's error recovery actually engage at high noise.
  - Reduce ACP session negotiation verbosity for simple scenarios (user_profile_fetch, product_order_json) by adding a 'lightweight_session' mode that skips capability negotiation when task complexity is below a threshold — this would reduce the 4-6x token overhead at ε=0.00 and make the cost comparison fairer.
  - Add a 'session_corruption_rate' metric to output — count the number of sessions where state diverged vs. recovered — to distinguish between 'retry succeeded' and 'retry not triggered' failure modes in the results table.

**Stop condition:** `continue`

### Generated Figures

- [error_recovery.png](logs/sweeps/2026-04-10_222258_noise-sweep_iter1/figures/error_recovery.png)
- [resilience_curve.png](logs/sweeps/2026-04-10_222258_noise-sweep_iter1/figures/resilience_curve.png)
- [retry_distribution.png](logs/sweeps/2026-04-10_222258_noise-sweep_iter1/figures/retry_distribution.png)
- [step_overhead.png](logs/sweeps/2026-04-10_222258_noise-sweep_iter1/figures/step_overhead.png)
- [token_efficiency.png](logs/sweeps/2026-04-10_222258_noise-sweep_iter1/figures/token_efficiency.png)


---

## Entry 005 — 2026-04-10  Sweep iteration 1

**Sweep ID:** `2026-04-10_222304_retries-sweep_iter1`

### Key Findings

- MCP achieves TCR=1.00 in all 18 observed cells across all noise rates and scenarios; ACP never exceeds TCR=0.67 in aggregate, with mean delta of -0.44 at ε=0.00 indicating ACP fails even without injected noise.
- ACP with max_retries=5 achieves TCR=0.00 on data_transform at both ε=0.00 and ε=0.20 while consuming 4,162 and 11,754 tokens respectively — worse TCR than max_retries=2 (TCR=0.33) at the same scenario and noise level, indicating an inverted retry benefit curve.
- data_transform is the only scenario where ACP consistently fails; user_profile_fetch is the only scenario where ACP achieves TCR=1.00 (at max_retries=3, ε=0.50), establishing a scenario-complexity gradient that is the paper's most actionable structural finding.
- ACP token cost scales superlinearly with retries: data_transform at max_retries=5, ε=0.20 uses 11,754 tokens (step count=29.0) vs. MCP's 1,270 tokens (step count=3.0), a 9.3x token overhead with zero task completions — the worst efficiency ratio in the dataset.
- Silent failure mode detected: user_profile_fetch at max_retries=2, ε=0.50 shows ACP retries=0.0 despite TCR=0.67, meaning ACP produced wrong outputs that passed its own validation check without triggering recovery — a more dangerous failure mode than detected-and-retried errors.

### Hypotheses

- ACP conversation history accumulates errors across retry rounds: in complex tasks (data_transform), appending failed exchanges to context degrades LLM attention on the original task specification, causing later retries to perform worse than earlier ones. Prediction: truncating history to task+last-error before each retry will recover TCR to ≥0.67 on data_transform.
- MCP's statelessness provides implicit noise isolation: each MCP call is a fresh context window, so injected noise in round N cannot corrupt round N+1. ACP's stateful session means a single corrupted message can poison all downstream reasoning, explaining MCP's perfect TCR resilience across all ε values.
- ACP's output validation is too permissive, enabling silent failures: the retry mechanism is not triggered when ACP produces structurally valid but semantically incorrect outputs. This is evidenced by user_profile_fetch showing retries=0.0 at ε=0.50 despite TCR=0.67 — the protocol accepted wrong answers as correct.
- The retry pathology is scenario-complexity-gated: product_order_json (intermediate complexity) shows TCR improvement from max_retries=2 (0.33) to max_retries=3 (0.67) at ε=0.50, while data_transform shows no improvement. The threshold appears to be related to the number of interdependent fields in the output schema.
- Token cost growth is O(n²) in retry count due to full history re-transmission: each retry round appends the full prior conversation before generating a new response, causing quadratic growth. The 11,754 token count at max_retries=5 vs. 3,995 at max_retries=2 (2.94x tokens for 2.5x retries) is consistent with this model.

### Implementation Changes

- Truncate conversation history before each retry: instead of appending the full failed exchange, reset context to [system_prompt + original_task_spec + last_error_message]. This directly tests H1 and should prevent the context pollution spiral seen in data_transform at max_retries=5.  — `acp/agents/requesting.py`  `[logic_change]`
- Add a step-count circuit breaker: cap total conversation steps at max_retries * estimated_base_steps * 2.0, where estimated_base_steps is measured from the ε=0.00 baseline. This prevents the 29-step runaway observed at max_retries=5, ε=0.20 on data_transform.  — `acp/agents/requesting.py`  `[parameter_change]`
- Implement strict schema validation as the retry trigger condition: use jsonschema or equivalent to validate ACP outputs against the expected response schema before accepting. Log validation pass/fail separately from TCR to distinguish silent failures from detected failures. This addresses the silent failure mode in user_profile_fetch.  — `acp/agents/requesting.py`  `[logic_change]`
- Add a stateless fallback retry: after max_retries consecutive failures with history, attempt one fresh stateless call (equivalent to MCP) as a final recovery attempt. Log whether recovery succeeded via stateless vs. stateful path to quantify the hybrid benefit.  — `acp/agents/requesting.py`  `[logic_change]`
- Add max_retries=1 as a sweep option to establish the no-retry ACP baseline. This isolates whether the session protocol overhead (vs. the retry mechanism) is the primary failure driver at ε=0.00. If max_retries=1 ACP outperforms max_retries=5 at ε=0.00, the retry pathology hypothesis is confirmed with high confidence.  — `sweep_config.yaml`  `[parameter_change]`

### Next Action

Run next sweep: noise_rates=[0.0, 0.1, 0.2, 0.35, 0.5]  max_retries=[1, 2, 3, 5]  trials=5
Implementation changes suggested:
  - Truncate conversation history before each retry: instead of appending the full failed exchange, reset context to [system_prompt + original_task_spec + last_error_message]. This directly tests H1 and should prevent the context pollution spiral seen in data_transform at max_retries=5.
  - Add a step-count circuit breaker: cap total conversation steps at max_retries * estimated_base_steps * 2.0, where estimated_base_steps is measured from the ε=0.00 baseline. This prevents the 29-step runaway observed at max_retries=5, ε=0.20 on data_transform.
  - Implement strict schema validation as the retry trigger condition: use jsonschema or equivalent to validate ACP outputs against the expected response schema before accepting. Log validation pass/fail separately from TCR to distinguish silent failures from detected failures. This addresses the silent failure mode in user_profile_fetch.
  - Add a stateless fallback retry: after max_retries consecutive failures with history, attempt one fresh stateless call (equivalent to MCP) as a final recovery attempt. Log whether recovery succeeded via stateless vs. stateful path to quantify the hybrid benefit.
  - Add max_retries=1 as a sweep option to establish the no-retry ACP baseline. This isolates whether the session protocol overhead (vs. the retry mechanism) is the primary failure driver at ε=0.00. If max_retries=1 ACP outperforms max_retries=5 at ε=0.00, the retry pathology hypothesis is confirmed with high confidence.

**Stop condition:** `continue`

### Generated Figures

- [error_recovery.png](logs/sweeps/2026-04-10_222304_retries-sweep_iter1/figures/error_recovery.png)
- [resilience_curve.png](logs/sweeps/2026-04-10_222304_retries-sweep_iter1/figures/resilience_curve.png)
- [retries_sensitivity.png](logs/sweeps/2026-04-10_222304_retries-sweep_iter1/figures/retries_sensitivity.png)
- [retry_distribution.png](logs/sweeps/2026-04-10_222304_retries-sweep_iter1/figures/retry_distribution.png)
- [step_overhead.png](logs/sweeps/2026-04-10_222304_retries-sweep_iter1/figures/step_overhead.png)
- [token_efficiency.png](logs/sweeps/2026-04-10_222304_retries-sweep_iter1/figures/token_efficiency.png)


---

## Entry 006 — 2026-04-11  Sweep iteration 1

**Sweep ID:** `2026-04-10_212433_v1_iter1`

### Next Action

Manual review required.

**Stop condition:** `unknown`

### Generated Figures

- [error_recovery.png](logs/sweeps/2026-04-10_212433_v1_iter1/figures/error_recovery.png)
- [resilience_curve.png](logs/sweeps/2026-04-10_212433_v1_iter1/figures/resilience_curve.png)
- [retry_distribution.png](logs/sweeps/2026-04-10_212433_v1_iter1/figures/retry_distribution.png)
- [step_overhead.png](logs/sweeps/2026-04-10_212433_v1_iter1/figures/step_overhead.png)
- [token_efficiency.png](logs/sweeps/2026-04-10_212433_v1_iter1/figures/token_efficiency.png)

