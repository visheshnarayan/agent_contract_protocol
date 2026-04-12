# ACP Development Log

Chronological record of all significant changes, with test results before and after.
Each entry links to a snapshot of the changed files in `devlog/snapshots/`.

---

## Entry 007 — 2026-04-11  Evaluation correctness overhaul + metric expansion

### Motivation

Entries 004 and 005 produced data where MCP TCR=1.00 at all noise rates while
ACP TCR collapsed under noise.  Before running larger sweeps, we identified
several compounding errors that made the comparison scientifically invalid:

1. **Evaluation asymmetry** — ACP's TCR was gated by its LLM verifier; MCP's TCR
   was gated by a permissive structural check (field presence only).  These are
   not comparable.
2. **Token undercounting in ACP** — negotiation, verification, and revision tokens
   were not counted.  A boolean `(interpretation.can_execute)` was being added
   as a token proxy, contributing 0 or 1.
3. **MCP rule-repair coupling** — `_attempt_repair()` fixes trailing commas and
   missing braces, the exact two patterns that SYNTAX_ERROR noise injects.
   ~2/3 of SYNTAX_ERROR corruptions were silently healed by MCP with zero LLM cost.
4. **`_save_params` using hardcoded defaults** — `params.json` always showed
   `max_retries=3` regardless of actual CLI arguments.
5. **Exceptions silently recorded as ABORTED** — when `propose_contract` threw
   (e.g. LM Studio JSON serialization error), the session recorded steps=1,
   tokens=0, ABORTED with no explanatory detail.
6. **Agent `reset()` not resetting `_total_tokens`** — if agents were reused
   across sessions (integration tests), tokens would bleed across sessions.

### Changes Made

#### `acp/primitives.py`
- Added `execute_tokens: int = 0` — tokens from `execute()` + `correct()` only
  (pure agentic task work).
- Added `overhead_tokens: int = 0` — tokens from negotiation + verification +
  revisions (protocol overhead).
- Added `verify_count: int = 0` — number of `verify_result()` calls per session.
- (Previously added, confirmed present) `exception_detail: Optional[str]` —
  exception message surfaced from session exception handler.

#### `acp/agents/base.py`
- Added `_tokens_by_label: dict[str, int] = {}` — per-call-type token accumulator.
  Each `_call(label=...)` invocation increments `_tokens_by_label[label]`.
- `reset()` now clears both `_total_tokens` and `_tokens_by_label`.

#### `acp/agents/requesting.py`
- `reset()` now calls `super().reset()` so `_total_tokens` is cleared on session
  start.
- `propose_contract()` — strips non-serializable entries from `task_spec` before
  calling `json.dumps()`.  Fixes "Object of type function is not JSON serializable"
  crash caused by `ground_truth_evaluator` callable in scenario dicts.

#### `acp/agents/responding.py`
- `reset()` now calls `super().reset()` (same fix as requesting agent).

#### `acp/session.py`
- `run()` stores `self._requesting_agent` and `self._responding_agent` refs so
  `_finalize()` can read their accumulated token totals.
- Exception handler sets `self._metrics.exception_detail = str(exc)`.
- Removed boolean token proxy: `self._metrics.tokens += interpretation.can_execute`
  deleted.
- `_run_execution_loop()` increments `self._metrics.verify_count += 1` after each
  `verify_result()` call.
- `_finalize()` now:
  - Sums `_total_tokens` from both agents for the `tokens` field.
  - Extracts `execute` + `correct` labels from `_responding_agent._tokens_by_label`
    for `execute_tokens`.
  - Computes `overhead_tokens = tokens - execute_tokens`.

#### `baseline/mcp_session.py`
- Added `use_rule_repair: bool = True` parameter to `MCPSession.__init__()`.
  When `False`, `_attempt_repair()` is skipped entirely.  This eliminates the
  SYNTAX_ERROR coupling where rule-based repair silently fixed 2/3 of injected
  syntax corruptions.
- Added `execute_tokens`, `overhead_tokens`, `verify_count` fields to `MCPMetrics`.
  - `execute_tokens` accumulates tokens from the main retry loop.
  - `overhead_tokens` accumulates tokens from helper agent invocations.
  - `verify_count` increments at each `_is_valid()` call.

#### `run_tests.py`
- Added `--mcp-no-rule-repair` CLI flag (`dest="mcp_no_rule_repair"`).  Passed
  to `MCPSession(use_rule_repair=...)`.
- `_save_params()` refactored to take the already-built `params` dict directly
  (fixes hardcoded-defaults bug).
- `mcp_rule_repair` added to `params` dict and `summary.md` parameter table.
- `TrialRecord` extended with `execute_tokens`, `overhead_tokens`, `verify_count`.
- `_save_csv()` added — writes two CSV files per run:
  - `results_agg.csv` — one row per (scenario, protocol) with all aggregate metrics
  - `results_trials.csv` — one row per trial with all per-trial metrics
- Failure accounting updated: distinguishes `EXCEPTION` / `ABORTED` / `ORACLE_FAIL`
  and includes `m.exception_detail[:80]` in the failure line.

#### `docs/EXPERIMENT_METHODOLOGY.md` (new)
- Captures design decisions and known limitations:
  - Oracle vs protocol-internal evaluation (Section 1)
  - The Strictness Tax and why ε=0 ACP loss is expected (Section 2)
  - Noise sampling asymmetry — per-trial seed, per-call RNG divergence (Section 3)
  - MCP rule-repair / SYNTAX_ERROR coupling analysis (Section 4)
  - Token metric definitions: `tokens`, `execute_tokens`, `overhead_tokens`,
    `verify_count` (Section 5)
  - Noise rate interpretation: per-call vs per-session probability (Section 6)

### Recommended sweep configuration (post-fix)

Two conditions for the paper's primary comparison:

```bash
# Primary — fair comparison: MCP without rule repair
python3 run_tests.py benchmark --backend anthropic --trials 5 \
  --noise 0.0 0.1 0.2 0.3 0.5 --acp-max-retries 3 --mcp-max-retries 3 \
  --mcp-no-rule-repair --label v2-primary \
  --scenarios product_order_json user_profile_fetch data_transform \
              invoice_generator ci_build_status metric_datapoint \
              expense_claim currency_conversion pagination_result

# Sensitivity — MCP with rule repair (MCP best-case)
python3 run_tests.py benchmark --backend anthropic --trials 5 \
  --noise 0.2 0.3 0.5 --acp-max-retries 3 --mcp-max-retries 3 \
  --label v2-mcp-best-case \
  --scenarios product_order_json expense_claim currency_conversion
```

### Smoke test results (v2 — before verifier fix)

LM Studio backend, 2 trials, ε=0.20:

| Scenario | ACP TCR | MCP TCR | ACP retries | ACP err_obj |
|---|---|---|---|---|
| product_order_json | 0.50 | 0.00 | 0.0 | 0.0 |
| expense_claim | 0.00 | 1.00 | 0.0 | 0.0 |

ACP `retries=0` in all trials — the verifier was rubber-stamping "PASS" on wrong outputs
(small LM Studio model defaults to `passed:true` without checking math/schema).
ACP `expense_claim` Trial 1 had **no noise** yet ORACLE_FAIL — model produced wrong totals
and verifier accepted them. Identified as verifier false-positive problem.

#### Fix: hybrid two-stage verifier (`acp/agents/requesting.py`)

`verify_result()` now runs deterministic structural checks before the LLM semantic call:

- **Stage 1 (deterministic)**: JSON parse → required fields → basic type check.
  Any failure returns an ErrorObject immediately, no LLM call.
- **Stage 2 (LLM)**: Only reached if structure passes. Checks `success_criteria`
  semantics (computed values, business logic).

This ensures the retry mechanism engages on structural failures regardless of
LLM model quality, which was the root cause of `retries=0` with small models.

### Smoke test results (v3 — after verifier fix)

LM Studio backend, 2 trials, ε=0.20:

| Scenario | ACP TCR | MCP TCR | ACP retries | ACP err_obj |
|---|---|---|---|---|
| product_order_json | 0.50 | 0.00 | 2.5 | 2.5 |
| expense_claim | 0.50 | 0.00 | 2.5 | 2.5 |

ACP retries and error_objects now non-zero — the protocol machinery is running correctly.
ACP outperforms MCP on both scenarios at ε=0.20. MCP TCR=0.00 is likely a model quality
floor (LM Studio too small to recover from corrupted JSON in a stateless retry).

### Anthropic API baseline results (before contract grounding fix)

ε=0.0, 3 trials, Claude Haiku:

| Scenario | ACP TCR | ACP retries | ACP err_obj | MCP TCR |
|---|---|---|---|---|
| product_order_json | 0.33 | 3.3 | 3.3 | 1.00 |
| expense_claim | 0.00 | 4.0 | 4.0 | 1.00 |

ACP aborts every trial even with no noise — retries exhausted every time.
Root cause: `propose_contract()` was asking the LLM to invent its own output schema
and success_criteria. The LLM added format constraints (`CLAIM-YYYYMMDD-NNN` for IDs,
specific enum values for categories) that diverge from what the oracle checks.
The verifier then enforces the contract's invented requirements, causing permanent
retry loops with no path to COMMIT.

#### Fix: task-spec-grounded contracts (`acp/agents/requesting.py`)

`propose_contract()` now:
- Uses `task_spec["output_fields"]` directly as `output_schema` (no LLM generation)
- Derives `success_criteria` from `task_spec["goal"]` + `task_spec["constraints"]` (no LLM)
- Only uses LLM for a one-sentence `task_description` (cosmetic only)

Stage 2 semantic verifier updated to:
- Check ONLY constraints explicitly listed in the contract
- Not invent format requirements not stated in the contract
- Fail only on clear violations (wrong computed totals, invalid enum values)

This aligns the contract schema with the oracle's field expectations and eliminates
false-negative verification loops at ε=0.

### Validation results (Entry 007 — complete)

After all fixes, Anthropic API (Claude Haiku/Sonnet default), 2026-04-11:

#### Baseline (ε=0.0, 3 trials, rule_repair=True):
```
product_order_json  ACP=1.00  MCP=1.00  Δ=+0.00
expense_claim       ACP=1.00  MCP=1.00  Δ=+0.00
```
- Both protocols succeed every trial at ε=0. MCP is extremely efficient (2 steps,
  342–560 tokens) vs ACP (13 steps, 6–7k tokens due to negotiation overhead).

#### Noise validation (ε=0.2, 5 trials, rule_repair=False):
```
product_order_json  ACP=0.80  MCP=0.00  Δ=+0.80
expense_claim       ACP=0.40  MCP=0.00  Δ=+0.40
```
- MCP 0/5 on EVERY trial, always exhausting max_retries=3 + helper agent
- ACP recovers via structured error feedback in 3–4 retries/session

---

## Entry 008 — 2026-04-11  MCP JSON normalization fairness fix

### Motivation

After the ε=0.2 noise validation, MCP showed TCR=0.00 on both scenarios.
Investigation revealed that MCP Trial 5 (`product_order_json`) and Trial 5
(`expense_claim`) **failed with no noise** (ε=0.2 but noise did not fire).
This is anomalous — at ε=0.0 with rule repair ON, both scenarios were 100%.

Root cause: `--mcp-no-rule-repair` disabled `_attempt_repair()` entirely,
including the JSON extraction step (handling markdown code fences like
` ```json ... ``` `). Anthropic's Claude sometimes wraps JSON in markdown
fences. Without extraction, `json.loads(output.strip())` fails on fenced output,
causing `_is_valid()` to return False and forcing retries even without noise.

This is an **asymmetry**: ACP's `_extract_json()` always handles markdown fences
(unconditional). MCP's fenced-JSON handling was accidentally disabled by `--mcp-no-rule-repair`.

The `use_rule_repair` flag was intended to control noise-specific structural repairs
(missing brace, trailing comma) — NOT basic JSON normalization. The fix separates
these two concerns.

### Changes Made

#### `baseline/mcp_session.py`
- `_is_valid()` now calls `_extract_json()` unconditionally before attempting
  `json.loads()`. This makes MCP's JSON parsing symmetric with ACP's `_extract_json`.
- Added `_extract_json()` static method (same regex logic as ACP's) to
  `MCPSession` — handles: direct JSON parse, markdown code fences, first `{...}` block.
- `_attempt_repair()` now handles ONLY noise-specific structural repairs:
  - missing brace (SYNTAX_ERROR/missing_brace noise) → append `}`
  - trailing comma (SYNTAX_ERROR/extra_comma noise) → remove `,}`
  - Removed the "extract JSON from prose" step — now handled by `_is_valid`.
- `final_output` now stores `json.dumps(parsed)` (normalized JSON string) instead
  of raw model output, so oracle always receives parseable input.

#### `docs/EXPERIMENT_METHODOLOGY.md`
- Section 4 extended with the JSON normalization asymmetry analysis and v2 fix.

### Impact assessment

With this fix, `--mcp-no-rule-repair` correctly means:
- MCP can parse markdown-fenced JSON (same as ACP — always on)
- MCP cannot fix missing braces or trailing commas caused by noise injection

Expected outcome: MCP TCR should be non-zero at ε=0.2 (no longer failing due to
fenced JSON). The noise-induced failures should still show ACP > MCP because ACP's
structured ErrorObjects guide recovery while MCP's stateless retry cannot.

### Next step

Re-run noise validation with the fix to confirm:
1. MCP TCR > 0 at ε=0.2 (JSON normalization fix working)
2. ACP TCR > MCP TCR at ε=0.2 (genuine protocol advantage)
3. Both protocols TCR = 1.0 at ε=0.0 (baseline still holds)

```bash
uv run python3 run_tests.py benchmark --backend anthropic --trials 5 \
  --noise 0.2 --mcp-no-rule-repair --label validate-noise-v2 \
  --scenarios product_order_json expense_claim
```

---

## Entry 009 — 2026-04-11  success_criteria goal-contract misalignment fix

### Motivation

After Entry 008's JSON normalization fix, a separate ACP failure mode was observed:
ACP `expense_claim` TCR=0.00 at ε=0.0 (no noise), exhausting `max_retries=4` every
trial.  MCP `expense_claim` TCR=1.00.  Root cause: the Stage 2 LLM verifier was
enforcing constraints not present in the oracle.

`propose_contract()` built `success_criteria` as:
```
f"{goal}. Hard requirements: {'; '.join(constraints)}."
```

For `expense_claim`, the `goal` text includes input-spec values:
```
"Generate an expense claim with 3 line items (meal: $45.00, transport: $28.50,
accommodation: $189.00)."
```

The Stage 2 verifier, seeing these values in `success_criteria`, checked that the
output items had EXACTLY $45.00, $28.50, $189.00.  The oracle does NOT check these
exact amounts — it only checks that `total_amount = sum(item amounts)`.

This produces **false-negative verifier rejections at ε=0** — the Strictness Tax
caused by goal-verifier misalignment, not semantic verification.

### Root cause analysis

The goal text serves two distinct purposes:
1. **Input spec** (for executor): what values to use (specific amounts, specific statuses)
2. **Output verification** (for verifier): what properties make the output correct (math, status validity)

These are semantically different.  Embedding goal text in `success_criteria` conflates
them.  The verifier sees "meal: $45.00" and correctly enforces it — but the oracle
doesn't require those exact amounts, so there's no path to convergence.

### Fix: success_criteria = constraints only

In `acp/agents/requesting.py`:
```python
# Before (broken):
success_criteria = f"{goal}. Hard requirements: {'; '.join(constraints)}."

# After (fixed):
success_criteria = '; '.join(constraints) if constraints else goal
```

The `task_description` (LLM-generated from goal) still carries the input-spec values
to the executor, so it knows what to produce.  The verifier only sees verifiable
output constraints, which now exactly match what the oracle checks.

For `product_order_json`, constraints already cover all oracle checks (positive int,
ISO date, etc.) — no change in behavior.

The `task_description` prompt was also updated to explicitly ask the LLM to include
specific values from the goal text, so the executor still receives complete input specification.

### Expected outcome

ACP `expense_claim` at ε=0.0: TCR should approach 1.00 (no false negatives at zero noise).
Both protocols tied at ε=0.0 → divergence emerges cleanly under noise at ε>0.

---

## Entry 010 — 2026-04-11  Deterministic oracle pipeline + confusion matrix metrics

### Motivation

After Entry 009's fixes, both protocols hit TCR=1.00 at ε=0 on the old
`product_order_json`/`expense_claim` scenarios. But these used an LLM-based
Stage 2 verifier that introduced non-deterministic false negatives — the same
code could pass one run and fail the next depending on model mood. This makes
the noise-level comparison noisy in its own right.

Additionally, the evaluation only tracked binary success/failure. For the paper's
central claim ("ACP prevents wrong answers, MCP commits them under noise") we
needed a confusion matrix: which sessions committed correct outputs (TP), which
committed wrong outputs (FP), which correctly rejected bad outputs (TN), and
which rejected outputs that would have been correct (FN = Strictness Tax).

### Changes Made

#### `scenarios/dataset_scenarios.py` (complete rewrite of evaluation layer)

Replaced LLM-judged pass/fail with **execution-based deterministic verifiers**
for five benchmark-grounded scenarios:

| Scenario | Source | Verifier |
|---|---|---|
| `spider_concert_hall` | Spider (CC BY-SA 4.0) | SQLite in-memory: execute query, check name=Royal Opera House + capacity=2256 |
| `spider_student_advisor` | Spider | SQLite in-memory: execute query, check COUNT=2 |
| `humaneval_has_close_elements` | HumanEval/0 (MIT) | `exec()` + 6 unit tests |
| `humaneval_sort_third` | HumanEval/33 (MIT) | `exec()` + 5 unit tests |
| `toolbench_weather_pipeline` | ToolBench-inspired | tools_called order + is_safe logic check |

Each scenario provides:
- `session_verifier: (str) -> (bool, Optional[str])` — used by `ACPSession.verify_result()` as `semantic_fn`, replaces LLM Stage 2 entirely. Returns rich error detail (exact test failure, SQL error) for the `ErrorObject`.
- `ground_truth_evaluator: (str) -> bool` — thin wrapper for `run_tests.py` oracle evaluation.

Key insight: since `session_verifier` and `ground_truth_evaluator` are the same
function, **ACP's verifier IS the oracle**. Zero Strictness Tax at ε=0.
`ErrorObject.description` contains the exact test failure, enabling targeted correction.

#### Oracle test vector bugs discovered and fixed

During validation, two test cases had wrong expected values:

1. `has_close_elements([1.0, 1.0], 0.0)` — expected `True` but canonical implementation
   (`abs(a-b) < threshold`) returns `False` (0.0 < 0.0 is false, strict less-than).
   Correct implementations were failing this test.

2. `sort_third([1, 2, 3, 5, 6, 3, 4, 8, 9, 2])` — expected `[1,2,3,5,6,3,2,8,9,4]`
   but `l[::3] = sorted([1,5,4,2]) = [1,2,4,5]` produces `[1,2,3,2,6,3,4,8,9,5]`.

Both corrected. Root cause: test cases were written from memory rather than running
the canonical implementation to derive expected outputs.

#### `acp/primitives.py`
- Added `last_attempted_output: Optional[str] = None` — last output the session
  tried, saved even on ABORT. Used to evaluate FN (oracle on last attempt even
  when the protocol failed to commit).

#### `acp/agents/requesting.py`
- `verify_result()` accepts new `semantic_fn=None` parameter.
  When provided, replaces the LLM Stage 2 call with deterministic execution.
  Returns structured `ErrorObject` with verifier error detail on failure.

#### `acp/session.py`
- `ACPSession.__init__()` accepts `session_verifier=None` parameter.
- Passes `semantic_fn=self.session_verifier` to `verify_result()`.
- Sets `self._metrics.last_attempted_output = raw_output` on EVERY execution
  attempt, including those that do not commit.

#### `baseline/mcp_session.py`
- Added `last_attempted_output: Optional[str] = None` to `MCPMetrics`.
  Saved after all retries exhausted — used for FN measurement on the MCP side.

#### `run_tests.py` — confusion matrix integration

`TrialRecord` extended with:
- `oracle_on_last: Optional[bool]` — oracle result on `last_attempted_output`.
  For successful sessions: same as `oracle_success`. For failed sessions:
  indicates whether the last attempt was actually correct (FN) or wrong (TN).
- `confusion` property: returns TP / FP / FN / TN string based on
  `(success, oracle_success, oracle_on_last)`.

`BenchmarkResult` extended with `tp`, `fp`, `fn`, `tn`, `precision`, `recall`,
`fp_rate` properties computed from trial confusion labels.

`_save_csv()` adds `confusion`, `oracle_on_last` columns to `results_trials.csv`
and `tp`, `fp`, `fn`, `tn`, `precision`, `recall`, `fp_rate` to `results_agg.csv`.

`_save_summary()` adds a Confusion Matrix table before the Full Metrics table.

Both trial loops updated to:
- Pass `session_verifier=scenario.get("session_verifier")` to `ACPSession`
- Compute `oracle_on_last` from `m.last_attempted_output` / `r.last_attempted_output`
- Pass `oracle_on_last` to `TrialRecord`

### Baseline validation results

Anthropic API (Claude Sonnet 4.6), ε=0.0, 3 trials, all 5 deterministic scenarios:

```
humaneval_has_close_elements  ACP=1.00  MCP=1.00
humaneval_sort_third           ACP=1.00  MCP=1.00
spider_concert_hall            ACP=1.00  MCP=1.00
spider_student_advisor         ACP=1.00  MCP=1.00
toolbench_weather_pipeline     ACP=1.00  MCP=1.00
```

ACP: ~13–21 steps, 1–3 retries, 5.6–9.2k tokens (negotiation + verification overhead).
MCP: 1 step, 0 retries, 341–572 tokens.
Both TCR=1.00 — baseline confirmed clean.

---

## Entry 011 — 2026-04-11  Per-session noise model + noise asymmetry analysis

### Motivation

After running the full ε ∈ {0.0, 0.1, 0.2, 0.3, 0.5} sweep on all 5 deterministic
scenarios (5 trials each), data analysis revealed a structural asymmetry in the
per-call noise model:

```
ε     ACP avg corruptions/trial  MCP avg corruptions/trial  ratio
0.1   0.60                       0.20                       3.0×
0.3   1.36                       0.60                       2.3×
0.5   2.32                       1.00                       2.3×
```

ACP faces ~2.3× more noise events per trial than MCP at the same ε. The reason:
- ACP makes ~4 RespondingAgent calls per session even at ε=0 (LLM errors on first
  attempt trigger 2 retries even without noise injection — see Entry 010 baseline).
  Each call independently draws the ε roll.
- MCP makes 1 LLM call per attempt. First attempt succeeds at ε=0, so noise exposure
  = 1 call at the ε draw.

When noise fires on an ACP retry, that retry fails, triggering another retry, which
also draws ε. Noise compounds through the retry stack. ACP is being tested harder
not because of protocol design but because it makes more calls.

### The per-call vs per-session distinction

Two valid noise models test different things:

| Model | Definition | Tests |
|---|---|---|
| **per-call** (current default) | Each LLM call independently draws ε | Protocol resilience under sustained adversarial conditions. Longer sessions face more cumulative noise. Stress test. |
| **per-session** | Noise fires at most once per session instance | Recovery quality: given one corruption event, which protocol recovers better? Controlled comparison. |

For the paper's primary claim ("ACP recovers from noise better than MCP"), the
per-session model is more scientifically defensible. The per-call model conflates
protocol quality with session length.

Even under per-session noise, ACP's recovery is structurally different from MCP's:
- ACP: `ErrorObject(description="Test failed: has_close_elements([...]) returned False, expected True")` + full session history → targeted, informed fix
- MCP: "previous attempt failed, here's the bad output, try again" → blind retry

### Changes Made

#### `acp/noise/injector.py`
- Added `per_session: bool = False` parameter to `NoiseInjector.__init__()`.
- When `per_session=True`: after `_corruption_count` reaches 1, all subsequent
  `maybe_corrupt()` calls return the raw output unchanged for that instance.
- Since `NoiseInjector` is instantiated fresh per trial (`seed=42+t`), the cap
  is automatically per-trial / per-session without any reset mechanism needed.

#### `run_tests.py`
- Added `--noise-per-session` CLI flag (`dest="noise_per_session"`).
  When set, `NoiseInjector(per_session=True)` for both ACP and MCP trial loops.
- Added `"noise_model": "per_session" | "per_call"` to `params` dict and
  `summary.md` parameter table so runs are self-documenting.

#### `docs/EXPERIMENT_METHODOLOGY.md`
- Section 8 (Noise Rate Interpretation) updated with per-session model description,
  the asymmetry data table, and guidance on which model to use for the paper's
  primary figure vs. appendix stress test.

### Recommended sweep configuration (paper primary)

```bash
# Per-session model — primary paper figure
for eps in 0.1 0.2 0.3 0.5
    uv run python3 run_tests.py benchmark --backend anthropic --trials 5 \
      --noise $eps --noise-per-session --label ps-eps$eps \
      --scenarios humaneval_has_close_elements humaneval_sort_third \
        spider_concert_hall spider_student_advisor toolbench_weather_pipeline
end

# Per-call model — appendix stress test (already collected as sweep-eps*)
```

### Expected outcome

Under per-session noise, ACP and MCP face the same number of corruption events.
The comparison then cleanly isolates protocol design:
- MCP: blind retry has ~ε probability of the retry also failing (independent draw)
  but since noise cap is 1, retry is guaranteed clean → MCP may recover
- ACP: structured `ErrorObject` gives the LLM the exact failure, session history
  gives full context → ACP should recover more reliably

The FP rate (wrong commits) remains the key safety metric. ACP should maintain
near-zero FP even at high ε because the session_verifier rejects wrong outputs.
MCP's FP rate tracks ε directly — it commits whatever passes `_is_valid()`.

---

## Entry 012 — 2026-04-11  Aggregated analysis and plotting pipeline

### Motivation

Each benchmark run produces a `results_agg.csv` and `summary.md` but comparing
across noise levels required manually inspecting multiple files.  For the paper
we need publication-quality resilience curves showing TCR vs ε, confusion matrix
breakdowns, FP rate curves, and token efficiency plots across all runs at once.

### Changes Made

#### `analyze_runs.py` (new file)

Standalone aggregation and plotting script.  Scans `logs/runs/` for run directories
matching a label prefix, merges all `results_agg.csv` files, and produces:

| Output | Description |
|---|---|
| `aggregated.csv` | All runs merged into one CSV — can be loaded in R/Excel |
| `resilience_curves.png` | TCR vs ε — mean across all scenarios + one panel per scenario |
| `confusion_breakdown.png` | TP/FP/FN/TN stacked bars vs ε, ACP and MCP side by side |
| `fp_rate.png` | FP rate vs ε — primary safety metric; shaded area under MCP curve |
| `token_efficiency.png` | Avg tokens vs ε; ACP execute/overhead split vs MCP total |
| `precision_recall.png` | Precision and recall vs ε |
| `report.md` | Text summary: mean TCR table, FP rate table, key finding bullets |

All figures use a consistent paper palette: ACP=blue (#2563EB), MCP=red (#DC2626),
TP=green, FP=red, FN=amber, TN=grey.

CLI usage:
```bash
# Aggregate all runs whose directory name contains "sweep-eps"
uv run python3 analyze_runs.py --label-prefix sweep-eps

# Aggregate specific runs
uv run python3 analyze_runs.py --runs logs/runs/dir1 logs/runs/dir2 --output logs/analysis/custom

# Skip figure generation (just aggregated CSV + report)
uv run python3 analyze_runs.py --label-prefix sweep-eps --no-plots
```

Works with both pandas (when available) and plain list-of-dicts fallback.
Uses `matplotlib.use("Agg")` for headless server compatibility.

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

