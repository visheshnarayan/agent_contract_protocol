# Experiment Methodology Notes

Design decisions, known limitations, and scientific framing for the ACP vs MCP
comparison study.  This document is a living reference — updated whenever a
methodology question is resolved or a new concern is identified.

---

## 1. Evaluation: Oracle vs Protocol-Internal Verdict

### The problem
The two protocols apply fundamentally different internal success checks:

| Protocol | Internal check | Failure mode |
|---|---|---|
| ACP | LLM-based `verify_result` — semantic, contract-aware | False negatives (valid output rejected) |
| MCP | Structural `_is_valid` — JSON parse + required fields present | False positives (invalid values accepted) |

If TCR is computed from these internal checks, the comparison is unfair: ACP is
penalized for having a stricter verifier, MCP is rewarded for having a permissive one.

### The fix: deterministic oracle evaluation
Each scenario ships a `ground_truth_evaluator: (output: str) -> bool` callable
that implements a **protocol-agnostic, deterministic** pass/fail check.  Both
protocols' final outputs are passed through the same oracle.  TCR is always
computed from oracle verdicts only:

```
oracle_success = ground_truth_evaluator(final_output)  # same fn for both
protocol_success = m.success                           # kept for debugging
TCR = oracle_successes / num_trials                    # canonical metric
```

The `protocol_success` field is retained in all output files to distinguish
between "the protocol thought it succeeded but the oracle disagreed" (MCP
false-positive problem) and "the protocol failed to commit any output"
(ACP over-strictness problem).

### ACP verification still matters — it drives the retry loop
The oracle is only for **measuring** TCR.  Inside the session, ACP's LLM verifier
still controls whether a retry is triggered.  The oracle has no effect on runtime
behavior.  This means:

- ACP may retry unnecessarily when its verifier produces a false negative, burning
  extra tokens without changing the oracle outcome.
- ACP may commit an output that the oracle then rejects, contributing to
  `ORACLE_FAIL` trial counts.

Both behaviors are real costs of ACP's design and will appear in the data.

---

## 2. The Strictness Tax (ACP Baseline Loss at ε=0)

At noise rate ε=0 (no injected corruption), ACP is expected to show TCR < 1.0
on some scenarios due to its LLM verifier.  This is not a bug — it is the
**Strictness Tax**: the latency, token cost, and false-negative rate introduced
by ACP's semantic verification layer.

### Why this is acceptable to report
The paper's claim is not "ACP always outperforms MCP" but "ACP is more resilient
under noise."  The Strictness Tax characterizes the cost of that resilience.
Readers should be told:

1. At ε=0, ACP's TCR may be lower than MCP's.  This is expected.
2. At ε>0, ACP's structured error recovery (ErrorObjects with correction hints)
   overcomes the Strictness Tax and produces higher TCR.
3. The crossover point (where ACP TCR > MCP TCR) will be identified from the
   noise sweep data.

### Open standards and verification decoupling
ACP's verification is intentionally decoupled from the application layer.  The
session does not call the `ground_truth_evaluator` at runtime — the LLM verifier
is the only verification mechanism the protocol knows about.

This is by design: a protocol that calls into application-specific oracles during
execution is not a general protocol, it's a hard-coded integration.  ACP's value
proposition is that a *good enough* LLM verifier + structured error feedback
outperforms a *perfect* oracle-free retry loop under noise.

If open-standard schema validators (jsonschema, OpenAPI) are available for a
given output type, they can be plugged into the `verify_result` path as a
supplemental structural check before the LLM semantic check.  This would reduce
the Strictness Tax for schema-deterministic scenarios.  This is noted as a future
implementation option, not part of the current experiment.

---

## 3. Noise Sampling Asymmetry

### What happens
Both ACP and MCP sessions for trial `t` use `NoiseInjector(seed=42 + t)`.
This seeds the RNG at the same initial state for both protocols.

However, the two protocols make a **different number of `maybe_corrupt()` calls**
per trial:
- ACP makes one call per execution attempt (execute or correct).
- MCP makes one call per main-loop attempt plus optionally one for the helper agent.
- ACP with `max_retries=3` makes up to 4 noise draws; MCP makes up to 5.

Because the RNG sequences diverge after the first call, the noise sequences are
only synchronized at attempt 1.  Subsequent attempts face noise sampled from
different positions in the same RNG stream.

### Why this is acceptable
This is **not a bias** — both protocols face ε-probability corruption per call,
drawn from the same seed-initialized RNG.  The divergence after attempt 1 is
statistically expected and does not systematically favor either protocol.

The seeding guarantees:
- Reproducibility: the same run with the same seed always produces identical results.
- First-attempt parity: both protocols face the same noise draw on their first
  execution attempt for each trial.

The paper should note that seeds are matched at trial level (not call level), and
that noise sequences are independent between attempts beyond the first.

---

## 4. MCP Rule-Repair Coupling with SYNTAX_ERROR Noise

### The problem
MCP's `_attempt_repair()` applies three rule-based fixes:
1. Extract JSON buried in prose (regex `{.*}`)
2. Append missing closing brace `}`
3. Remove trailing comma `,}`

The `SYNTAX_ERROR` noise type uses three strategies:
1. **`missing_brace`** — removes the last `}` or `]`  → directly healed by fix (2)
2. **`corrupt_colon`** — replaces `:` with `=>`  → NOT healed by any fix
3. **`extra_comma`** — inserts `,}` before the closing brace  → directly healed by fix (3)

Result: ~2/3 of SYNTAX_ERROR injections are silently repaired by MCP's rule layer
before `_is_valid` is even called.  MCP has zero LLM cost for recovering from
these noise types, while ACP must spend tokens on error feedback and a `correct()`
call.

### The fix (v1)
A `use_rule_repair: bool = True` flag was added to `MCPSession`.  The CLI exposes
`--mcp-no-rule-repair` to disable it.

### JSON normalization asymmetry (v2 fix — critical)
The original `_attempt_repair` bundled JSON extraction (handling markdown code
fences, prose wrapping) together with noise-specific structural repairs (missing
brace, trailing comma).  When `--mcp-no-rule-repair` was applied, it disabled
BOTH, making MCP unable to parse its own model's responses when the model wraps
output in markdown code fences.

ACP's `_extract_json` handles markdown fences unconditionally — it is always
active regardless of any repair flag.  This created an unfair asymmetry: at
ε=0.2 with `--mcp-no-rule-repair`, MCP failed 100% of trials not because of
noise but because it could not parse valid JSON wrapped in ` ```json ... ``` `.

**Fix**: `_is_valid()` now calls `_extract_json()` (same regex logic as ACP's
`_extract_json`) before `json.loads()`.  This is unconditional — basic JSON
normalization is not controlled by `use_rule_repair`.  The `_attempt_repair()`
method now handles ONLY noise-specific structural repairs (missing brace,
trailing comma) when `use_rule_repair=True`.

This makes the two protocols symmetric:
- Both always extract JSON from prose/markdown as a baseline
- ACP additionally issues structured ErrorObjects when extraction fails
- MCP additionally (with rule repair) fixes specific structural noise patterns

**Recommended sweep configuration for the paper:**
- **Primary results** (`--mcp-no-rule-repair`): MCP without noise-specific rule
  repair.  This represents a standard MCP deployment where no application-layer
  syntax fixup logic exists.  This is the fair comparison for the paper's main claim.
- **Sensitivity analysis** (default, with repair): MCP with noise-specific repair.
  Represents MCP's best case when a developer has hand-coded syntax fixups.  The
  delta between the two MCP configurations isolates the structural repair benefit.

---

## 5. Goal Text vs Success Criteria Separation

### The problem
`propose_contract()` originally built `success_criteria` as `f"{goal}. Hard requirements: {constraints}"`.
For scenarios where the goal text contains input-spec values (e.g., "meal: $45.00, transport: $28.50,
accommodation: $189.00"), the Stage 2 LLM verifier enforces those exact values.  The oracle
does not check exact values — it checks structural correctness (total = sum of items).

Result: ACP `expense_claim` TCR=0.00 at ε=0 because the verifier kept rejecting outputs
that used the wrong amounts, OR kept hallucinating failures on the correct amounts.  This
is **goal-verifier misalignment**, not noise-induced failure.

### The fix
`success_criteria` is now derived ONLY from `constraints`:
```python
success_criteria = '; '.join(constraints) if constraints else goal
```

The `task_description` (LLM-generated from the full `goal` text) carries input-spec
values to the executor.  The verifier only sees verifiable output constraints.

This makes verifier and oracle check exactly the same properties at ε=0:
both check math correctness, type constraints, and enum validity — not specific
example values that were meant as task inputs.

### Design principle
Goal text = **what to generate** (executor's input spec).
Constraints = **what makes the output correct** (verifier's check list).
These must be kept separate in the contract.

---

## 7. Token Metrics Definitions

The following token metrics are tracked per session and included in all output
files:

| Metric | Definition | ACP | MCP |
|---|---|---|---|
| `tokens` | Total tokens across all LLM calls in the session | Sum of requesting + responding agent tokens | Sum of main loop + helper agent tokens |
| `execute_tokens` | Tokens spent on actual task execution | Responding agent `execute()` + `correct()` calls only | Main retry loop calls (all attempts) |
| `overhead_tokens` | Protocol cost beyond execution | `tokens - execute_tokens` (negotiation + verification + revisions) | Helper agent tokens only |
| `verify_count` | Number of output validation calls | Calls to `verify_result()` in the session | Calls to `_is_valid()` (main loop + helper) |

### Net task tokens (execute_tokens)
The `execute_tokens` field isolates the "pure agentic work" — the LLM tokens
spent on actually producing the task output.  It excludes:
- Contract proposal and negotiation (ACP only)
- Interpretation evaluation (ACP only)
- Result verification (ACP `verify_result` calls)
- Contract revision generation (ACP only)
- Helper agent repair (MCP only, goes to `overhead_tokens`)

For ACP: `overhead_tokens = negotiate + verify + revise` (all protocol machinery)
For MCP: `overhead_tokens = helper_agent` (the only non-task LLM call in MCP)

This separation allows the paper to make two distinct claims:
1. "ACP spends X more tokens on protocol overhead than MCP per session"
2. "ACP's task-execution tokens (execute_tokens) are comparable to MCP's at ε=0,
   but MCP's grow faster at high ε because it doesn't recover efficiently"

### verify_count and retry calibration
The `verify_count` metric tracks how many times the protocol attempted to validate
an output in a session.  For ACP, this equals the number of execution attempts
(each attempt is followed by one `verify_result` call).  For MCP, this equals
the number of `_is_valid` checks.

This metric is primarily useful for **calibrating the retry budget**:
- A session where `verify_count == max_retries + 1` exhausted its retry budget
- A session where `verify_count == 1` succeeded (or failed) on the first attempt
- High `verify_count` + low TCR = lots of retrying without recovery = wrong retry budget

The oracle evaluation is the ground truth for whether the right number of retries
was used.  If ACP with `max_retries=3` achieves 0.80 TCR but ACP with `max_retries=5`
achieves only 0.82 TCR, the marginal return on the 4th and 5th retries is too small
to justify the token cost.  The retry sweep data should inform this decision.

---

## 8. Noise Rate Interpretation and Model Selection

### Two noise models

Two valid noise models are supported (controlled by `--noise-per-session` flag):

| Model | Behaviour | Use for |
|---|---|---|
| **per-call** (default) | Each LLM call independently draws ε — noise can fire multiple times per session | Stress-testing protocol resilience under sustained adversarial conditions |
| **per-session** (`--noise-per-session`) | Noise fires at most once per session instance — after first corruption, subsequent calls pass through clean | Primary ACP vs MCP comparison: controlled recovery quality study |

### Observed noise exposure asymmetry (per-call model)

Empirical data from the ε sweep (5 trials, 5 scenarios, Claude Sonnet 4.6):

| ε | ACP avg corruptions/trial | MCP avg corruptions/trial | Ratio |
|---|---|---|---|
| 0.1 | 0.60 | 0.20 | 3.0× |
| 0.3 | 1.36 | 0.60 | 2.3× |
| 0.5 | 2.32 | 1.00 | 2.3× |

ACP faces ~2.3× more corruption events per trial than MCP at the same ε.  Root
cause: ACP makes ~4 RespondingAgent calls per session even at ε=0 (LLM errors on
first attempt trigger retries without noise).  MCP makes 1 call per attempt.
When noise fires on an ACP retry, that retry fails, triggering another retry that
also draws ε — noise compounds through the retry stack.

This means the per-call model tests "which protocol tolerates *more total* noise
events" rather than "which protocol *recovers better* from a single noise event."
For the paper's primary claim, the per-session model is more appropriate.

### Per-call model interpretation

The per-call rate ε is the **per-call injection probability**.  A session with 4
LLM calls at ε=0.50 has:
- Expected corruptions = 4 × 0.50 = 2.0
- P(at least one corruption) = 1 − (0.50)⁴ = 93.75%

At ε=0.20 with 4 calls:
- Expected corruptions = 0.80
- P(at least one) = 1 − (0.80)⁴ = 59%

### Reporting guidance

- **Primary paper figure**: per-session model (`--noise-per-session`), label prefix `ps-eps*`.
  Headline claim: "Given one noise event, ACP recovers with higher TCR and lower FP rate."
- **Appendix**: per-call model (already collected as `sweep-eps*`).
  Headline: "Under sustained noise, ACP degrades more gracefully but eventually
  exhausts retries; MCP's FP rate grows linearly with ε."

The `noise_hit` and `tcr_noise_hit` fields separate trials where noise actually
fired from those where it didn't, useful for both models.
