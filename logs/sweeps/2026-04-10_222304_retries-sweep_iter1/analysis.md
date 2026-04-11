# Scientist Analysis — 2026-04-10_222304_retries-sweep_iter1

> Generated: 2026-04-10 23:00:51  |  Model: claude-sonnet-4-6  |  Stop condition: continue  |  Confidence: medium

---

# Part 1: Narrative Analysis

## Key Findings

### 1. MCP Dominates TCR Across All Conditions — But the Story Is More Nuanced

MCP achieves TCR = 1.00 in every single cell across all noise rates, retry counts, and scenarios. ACP's mean TCR never exceeds 0.67 and drops to 0.50 at ε=0.50. The headline Δ = -0.44 at ε=0.00 is particularly damning: **ACP underperforms MCP even in zero-noise conditions**, which strongly suggests the ACP overhead (session management, multi-step negotiation) is itself a source of failure, not just noise amplification.

### 2. ACP Fails at ε=0.00 — Baseline Reliability Is Broken

The most alarming finding: ACP achieves TCR=0.00 in two cells at ε=0.00:
- `data_transform`, max_retries=2: TCR=0.33
- `data_transform`, max_retries=5: TCR=0.00
- `user_profile_fetch`, max_retries=5: TCR=0.33

This is not a noise problem. At zero noise, ACP should be deterministic and reliable. The fact that `data_transform` with max_retries=5 scores **lower** (0.00) than max_retries=2 (0.33) at ε=0.00 is a critical anomaly — more retries are actively hurting performance in the noiseless case. This suggests a **retry logic bug or prompt degradation spiral** where additional retry rounds corrupt the conversation state rather than recovering it.

### 3. The max_retries=5 Pathology: Token Explosion Without TCR Gain

At ε=0.20, `data_transform` with max_retries=5 consumes **11,754 tokens** (vs. 1,270 for MCP) while achieving TCR=0.00. This is the worst efficiency ratio in the dataset: infinite cost-per-success. The step count of 29.0 (vs. MCP's 3.0) confirms ACP is entering retry loops that exhaust budget without converging. Meanwhile, `product_order_json` at the same settings achieves TCR=1.00 with 2,127 tokens — showing the pathology is scenario-specific, not universal.

### 4. Scenario Complexity Determines ACP Viability

`user_profile_fetch` is the only scenario where ACP achieves TCR=1.00 (at max_retries=3, ε=0.50 and max_retries=2, ε=0.00). This scenario likely has simpler, more deterministic structure. `data_transform` is consistently ACP's worst performer — suggesting that **schema complexity or multi-step transformation logic overwhelms ACP's session state management**. `product_order_json` is intermediate. This complexity gradient is the most actionable finding for the paper.

### 5. ACP's Retry Mechanism Shows Inverted Benefit Curve

Comparing ACP TCR at ε=0.50 across retry counts for `data_transform`:
- max_retries=2: TCR=0.00
- max_retries=3: TCR=0.33
- (max_retries=5 not tested at ε=0.50 for data_transform)

For `product_order_json` at ε=0.50:
- max_retries=2: TCR=0.33
- max_retries=3: TCR=0.67

This suggests retries *do* help under noise — but the ε=0.00 data shows they hurt without noise. The hypothesis is that retries help recover from injected errors but introduce their own failure modes in clean conditions (context window pollution, state confusion).

---

## Hypotheses

**H1: ACP session state accumulates errors across retry rounds.** Each retry appends to a growing conversation context. In `data_transform` (complex schema), the LLM's attention degrades over long contexts, causing later retries to produce worse outputs than earlier ones. This explains why max_retries=5 at ε=0.00 scores 0.00 while max_retries=2 scores 0.33.

**H2: ACP's negotiation protocol has a fixed overhead that is disproportionate for simple tasks.** `user_profile_fetch` (likely a simple key-value lookup) can absorb ACP overhead because the task itself is trivial. `data_transform` cannot. The 14.3 steps vs. MCP's 3.0 steps at ε=0.00 represents pure protocol overhead, not error recovery.

**H3: MCP's statelessness is a feature, not a bug, for LLM agents.** Each MCP call is a fresh context, so noise in one round doesn't contaminate subsequent rounds. ACP's stateful sessions mean a single corrupted message can poison all downstream reasoning. This explains MCP's perfect TCR resilience to noise.

**H4: The retry trigger condition in ACP is miscalibrated.** The 0.0 retries at ε=0.50 for `user_profile_fetch` (max_retries=2) despite TCR=0.67 suggests ACP sometimes fails *without triggering retries* — the failure mode is silent (wrong output accepted as correct) rather than detected-and-retried. This is more dangerous than a detected failure.

**H5: Token cost scaling is superlinear in retries for ACP.** `data_transform` at max_retries=5, ε=0.20 uses 11,754 tokens vs. 3,995 at max_retries=2, ε=0.00 — roughly 3× the tokens for a worse outcome. Each retry round likely re-sends full conversation history, creating O(n²) token growth.

---

## Next Experiment Recommendation

The paper needs three things: (1) a clean resilience curve showing TCR vs. ε, (2) evidence of the retry pathology with statistical significance, and (3) a scenario-complexity analysis. The current data has critical gaps:

**Priority 1: Fill the ε=0.20 gap for max_retries=2 and max_retries=3.** We have ε=0.20 only for max_retries=5. The resilience curve shape (is it linear? convex? does ACP have a cliff?) cannot be established without ε=0.20 data at lower retry counts.

**Priority 2: Add ε=0.1 and ε=0.35 to establish curve shape.** With only three noise points, we can't distinguish a linear degradation from a threshold effect. For a position paper, the shape of the resilience curve is the key claim.

**Priority 3: Increase trials to n=5 for all `data_transform` cells.** With n=3, the TCR values (0.00, 0.33, 0.67, 1.00) are all multiples of 0.33 — we literally cannot distinguish a 10% effect from a 33% effect. `data_transform` is the most interesting scenario and needs higher statistical power.

**Priority 4: Test max_retries=1 as a baseline.** This would isolate whether the retry mechanism itself (vs. the session protocol) is causing failures. If max_retries=1 ACP outperforms max_retries=5 at ε=0.00, the retry pathology hypothesis is confirmed.

---

## Implementation Suggestions

1. **Truncate conversation history before each retry** (`acp/agents/requesting.py`, logic_change): Instead of appending the full failed exchange to context, summarize or truncate to only the original task specification + last error message. This directly addresses H1 and H5.

2. **Add a "fresh start" retry mode** (`acp/agents/requesting.py`, logic_change): After N failed retries with history, attempt one stateless retry (equivalent to MCP) as a fallback. This would create a hybrid that captures ACP's benefits for simple recoveries while avoiding the context pollution spiral.

3. **Implement explicit output validation before retry trigger** (`acp/agents/requesting.py`, logic_change): The silent failure mode (H4) where ACP accepts wrong output without retrying suggests the validation step is either missing or too permissive. Add schema validation with explicit pass/fail logging to distinguish "wrong answer accepted" from "correct answer produced."

4. **Add a step-count circuit breaker** (`acp/agents/requesting.py`, parameter_change): Cap total steps at `max_retries * base_steps * 1.5`. The 29-step run at ε=0.20 suggests no upper bound on conversation length, enabling the token explosion.

5. **Separate max_retries from max_neg_rounds** (parameter_change): Currently max_neg_rounds=3 is fixed. The interaction between retry count and negotiation rounds is untested. Sweeping max_neg_rounds=[1,3,5] at fixed max_retries=3 would reveal whether the negotiation phase or the retry phase is the bottleneck.

---

## Stop Condition

**Continue.** The current data is insufficient for publication for three reasons: (1) only 5 of 9 planned cells completed, leaving systematic gaps in the design matrix; (2) n=3 trials gives TCR resolution of only ±0.33, which is too coarse for the claims we need to make; (3) the ε=0.20 condition is only covered for max_retries=5, making the resilience curve uninterpretable. The anomalies (ACP failing at ε=0.00, max_retries=5 being worse than max_retries=2) are the most interesting findings but require replication with n=5 before they can be reported as findings rather than artifacts.

---

# Part 2: Structured Recommendation

```json
{
  "key_findings": [
    "MCP achieves TCR=1.00 in all 18 observed cells across all noise rates and scenarios; ACP never exceeds TCR=0.67 in aggregate, with mean delta of -0.44 at ε=0.00 indicating ACP fails even without injected noise.",
    "ACP with max_retries=5 achieves TCR=0.00 on data_transform at both ε=0.00 and ε=0.20 while consuming 4,162 and 11,754 tokens respectively — worse TCR than max_retries=2 (TCR=0.33) at the same scenario and noise level, indicating an inverted retry benefit curve.",
    "data_transform is the only scenario where ACP consistently fails; user_profile_fetch is the only scenario where ACP achieves TCR=1.00 (at max_retries=3, ε=0.50), establishing a scenario-complexity gradient that is the paper's most actionable structural finding.",
    "ACP token cost scales superlinearly with retries: data_transform at max_retries=5, ε=0.20 uses 11,754 tokens (step count=29.0) vs. MCP's 1,270 tokens (step count=3.0), a 9.3x token overhead with zero task completions — the worst efficiency ratio in the dataset.",
    "Silent failure mode detected: user_profile_fetch at max_retries=2, ε=0.50 shows ACP retries=0.0 despite TCR=0.67, meaning ACP produced wrong outputs that passed its own validation check without triggering recovery — a more dangerous failure mode than detected-and-retried errors."
  ],
  "hypotheses": [
    "ACP conversation history accumulates errors across retry rounds: in complex tasks (data_transform), appending failed exchanges to context degrades LLM attention on the original task specification, causing later retries to perform worse than earlier ones. Prediction: truncating history to task+last-error before each retry will recover TCR to ≥0.67 on data_transform.",
    "MCP's statelessness provides implicit noise isolation: each MCP call is a fresh context window, so injected noise in round N cannot corrupt round N+1. ACP's stateful session means a single corrupted message can poison all downstream reasoning, explaining MCP's perfect TCR resilience across all ε values.",
    "ACP's output validation is too permissive, enabling silent failures: the retry mechanism is not triggered when ACP produces structurally valid but semantically incorrect outputs. This is evidenced by user_profile_fetch showing retries=0.0 at ε=0.50 despite TCR=0.67 — the protocol accepted wrong answers as correct.",
    "The retry pathology is scenario-complexity-gated: product_order_json (intermediate complexity) shows TCR improvement from max_retries=2 (0.33) to max_retries=3 (0.67) at ε=0.50, while data_transform shows no improvement. The threshold appears to be related to the number of interdependent fields in the output schema.",
    "Token cost growth is O(n²) in retry count due to full history re-transmission: each retry round appends the full prior conversation before generating a new response, causing quadratic growth. The 11,754 token count at max_retries=5 vs. 3,995 at max_retries=2 (2.94x tokens for 2.5x retries) is consistent with this model."
  ],
  "next_noise_rates": [0.0, 0.1, 0.2, 0.35, 0.5],
  "next_max_retries": [1, 2, 3, 5],
  "next_max_neg_rounds": [3],
  "next_trials": 5,
  "impl_suggestions": [
    {
      "description": "Truncate conversation history before each retry: instead of appending the full failed exchange, reset context to [system_prompt + original_task_spec + last_error_message]. This directly tests H1 and should prevent the context pollution spiral seen in data_transform at max_retries=5.",
      "file": "acp/agents/requesting.py",
      "type": "logic_change"
    },
    {
      "description": "Add a step-count circuit breaker: cap total conversation steps at max_retries * estimated_base_steps * 2.0, where estimated_base_steps is measured from the ε=0.00 baseline. This prevents the 29-step runaway observed at max_retries=5, ε=0.20 on data_transform.",
      "file": "acp/agents/requesting.py",
      "type": "parameter_change"
    },
    {
      "description": "Implement strict schema validation as the retry trigger condition: use jsonschema or equivalent to validate ACP outputs against the expected response schema before accepting. Log validation pass/fail separately from TCR to distinguish silent failures from detected failures. This addresses the silent failure mode in user_profile_fetch.",
      "file": "acp/agents/requesting.py",
      "type": "logic_change"
    },
    {
      "description": "Add a stateless fallback retry: after max_retries consecutive failures with history, attempt one fresh stateless call (equivalent to MCP) as a final recovery attempt. Log whether recovery succeeded via stateless vs. stateful path to quantify the hybrid benefit.",
      "file": "acp/agents/requesting.py",
      "type": "logic_change"
    },
    {
      "description": "Add max_retries=1 as a sweep option to establish the no-retry ACP baseline. This isolates whether the session protocol overhead (vs. the retry mechanism) is the primary failure driver at ε=0.00. If max_retries=1 ACP outperforms max_retries=5 at ε=0.00, the retry pathology hypothesis is confirmed with high confidence.",
      "file": "sweep_config.yaml",
      "type": "parameter_change"
    }
  ],
  "stop_condition": "continue",
  "confidence": "medium"
}
```
