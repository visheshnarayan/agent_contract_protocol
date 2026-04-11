# Scientist Analysis — 2026-04-10_222258_noise-sweep_iter1

> Generated: 2026-04-10 22:43:30  |  Model: claude-sonnet-4-6  |  Stop condition: continue  |  Confidence: medium

---

# Part 1: Narrative Analysis

## Key Findings

### 1. MCP Dominates Across All Conditions — But the Story Is Nuanced

MCP achieves TCR=1.00 in every single cell except `data_transform` at ε=0.50 (TCR=1.00, steps=3.3) and `product_order_json` at ε=0.50 (TCR=1.00). The aggregate Δ at ε=0.50 is −0.67, entirely driven by ACP's collapse. This is a clean, monotonic degradation story for ACP, but MCP's robustness is suspiciously perfect — worth scrutinizing methodologically (see Anomalies below).

### 2. ACP's Failure Mode Is Scenario-Specific, Not Noise-Specific

`data_transform` is the critical outlier: ACP fails even at ε=0.00 (TCR=0.67), while `product_order_json` and `user_profile_fetch` both achieve TCR=1.00 at ε=0.00–0.20. This means ACP's baseline reliability is scenario-dependent — the structured session overhead introduces failure modes *independent of noise*. The `data_transform` scenario likely involves more complex state management or longer multi-turn exchanges where ACP's session machinery can deadlock or misroute even without injected noise.

### 3. ACP Token Cost Is Disproportionately High and Noise-Sensitive

At ε=0.00, ACP uses 5681 tokens for `data_transform` vs. MCP's 1242 — a **4.6× overhead**. At ε=0.50, ACP uses 7107 tokens (still failing at TCR=0.33). For `product_order_json` at ε=0.10, ACP uses 3077 tokens vs. MCP's 467 — a **6.6× overhead** — while achieving the same TCR=1.00. This means ACP's error-correction machinery is burning tokens on retries without proportional TCR benefit in the moderate-noise regime.

### 4. ACP's Retry Mechanism Shows Inverted Behavior at ε=0.50

For `product_order_json` at ε=0.50, ACP records 0.0 retries and TCR=0.33 with only 308 tokens and 4.7 steps. This is *lower* token usage than at ε=0.10 (3077 tokens, 1.7 retries). This suggests ACP is **failing fast** at high noise — the session is corrupted early enough that the retry logic never engages, or the agent gives up before exhausting retries. Similarly, `user_profile_fetch` at ε=0.50 shows 0.0 retries with TCR=0.33. The retry mechanism appears to be bypassed precisely when it's most needed.

### 5. The ε=0.20→0.50 Transition Is the Critical Cliff

Mean ACP TCR is flat at 0.78 for ε=0.10 and ε=0.20, then drops to 0.33 at ε=0.50. This suggests a phase transition somewhere between ε=0.20 and ε=0.50. The paper needs data at ε=0.30 and ε=0.40 to characterize whether this is a sharp cliff (supporting a "critical noise threshold" narrative) or a gradual slope. The ε=0.30 cell was listed in the sweep config but marked as not completed — this is a gap that must be filled.

## Hypotheses

**H1: ACP's session initialization overhead creates a baseline failure mode in complex scenarios.** `data_transform` requires multi-step state negotiation that can fail even without noise. The 18.3 steps at ε=0.00 (vs. MCP's 3.0) suggests ACP is doing substantial session setup work that can itself fail. Hypothesis: ACP's session handshake has a fixed failure probability ~0.15–0.20 per trial that compounds with noise.

**H2: ACP's retry logic triggers on message-level errors but not on session-level corruption.** The 0.0 retries at ε=0.50 with TCR=0.33 suggests the retry counter is not being incremented when the session fails catastrophically. The retry mechanism may only handle recoverable errors (e.g., malformed JSON in a single message) but not unrecoverable session state corruption (e.g., lost context, mismatched session IDs). This would explain why max_retries=3 provides no benefit at high noise.

**H3: MCP's statelessness is inherently noise-resilient because each call is independent.** A noisy message in MCP causes at most one failed call, which is retried independently. In ACP, a noisy message can corrupt shared session state, causing all subsequent messages in the session to fail. This is the core mechanistic claim for the paper.

**H4: The token cost asymmetry reflects ACP's negotiation overhead, not error recovery.** Even at ε=0.00, ACP uses 4–6× more tokens. This suggests the overhead is structural (session establishment, capability negotiation, state synchronization) rather than noise-induced. The noise-induced overhead is additive on top of this baseline.

## Anomalies and Methodological Concerns

**Concern 1: MCP TCR=1.00 everywhere is suspicious.** With only 3 trials per cell and noise rates up to ε=0.50, we'd expect at least some MCP failures by chance. Either MCP's retry logic is very effective, the noise injection doesn't affect MCP's simpler message structure, or 3 trials is insufficient to observe rare failures. This needs more trials (n=10+) at ε=0.50 to establish MCP's true failure rate.

**Concern 2: The ε=0.30 cell is missing.** The sweep config lists ε=0.30 but only 4 of 5 noise rates completed. This is a critical gap — ε=0.30 is likely where ACP starts degrading significantly. The paper cannot characterize the resilience curve shape without this point.

**Concern 3: n=3 trials produces high variance.** With TCR measured as 0/3, 1/3, 2/3, or 3/3, the resolution is 0.33. We cannot distinguish TCR=0.40 from TCR=0.67. For the paper, cells with TCR ∈ {0.33, 0.67} need at least n=10 trials to establish confidence intervals.

**Concern 4: ACP's 0.0 retries at ε=0.50 needs investigation.** If the retry mechanism isn't engaging at high noise, the max_retries=3 parameter is not being tested. We need to add logging to confirm whether retries are being attempted and failing, or never being triggered.

## Next Experiment Recommendation

Priority 1: Fill the ε=0.30 gap and add ε=0.40 to characterize the cliff shape. Run n=10 trials per cell (not 3) for ε ∈ {0.20, 0.30, 0.40, 0.50} to get proper confidence intervals around the transition region.

Priority 2: Test max_retries ∈ {1, 5, 10} at ε=0.50 to determine if the retry mechanism *can* help at high noise, or if the failure mode is fundamentally unrecoverable regardless of retry budget.

Priority 3: Run n=10 trials for MCP at ε=0.50 across all scenarios to establish whether MCP's TCR=1.00 is real or a small-sample artifact.

Priority 4: Add `data_transform` at ε=0.00 with n=10 trials to precisely characterize ACP's baseline failure rate (currently estimated at ~0.33 from 3 trials).

---

# Part 2: Structured Recommendation

```json
{
  "key_findings": [
    "ACP TCR collapses to 0.33 at ε=0.50 across all three scenarios, while MCP maintains TCR=1.00, producing a mean Δ=-0.67 — the largest gap observed and the paper's headline result.",
    "ACP fails at baseline (ε=0.00, TCR=0.67) in data_transform despite max_retries=3, indicating scenario-specific structural failure modes independent of noise injection.",
    "ACP's retry mechanism shows 0.0 retries at ε=0.50 in product_order_json and user_profile_fetch despite TCR=0.33, suggesting the retry logic is bypassed under high-noise session corruption — the mechanism fails precisely when most needed.",
    "ACP token overhead is 4.6–6.6× MCP even at ε=0.00, confirming the cost asymmetry is structural (session setup) not noise-induced; noise adds further overhead on top (e.g., 891→3077 tokens in product_order_json from ε=0.00 to ε=0.10).",
    "The ε=0.20→0.50 transition represents a phase cliff in ACP TCR (0.78→0.33), but the ε=0.30 cell is missing from the sweep, leaving the cliff shape uncharacterized — a critical gap for the resilience curve narrative."
  ],
  "hypotheses": [
    "ACP session state corruption is non-recoverable under high noise: a noisy message corrupts shared context such that all subsequent session messages fail, while MCP's stateless calls fail independently and are retried without cascading effects.",
    "ACP's retry logic is conditioned on message-level parse errors, not session-level state corruption — explaining why retries=0.0 at ε=0.50 despite TCR=0.33; the failure mode is outside the retry trigger condition.",
    "data_transform's ACP baseline failure (TCR=0.67 at ε=0.00) reflects a session initialization deadlock or state negotiation failure in complex multi-step scenarios, not noise — ACP's overhead introduces a scenario-complexity-dependent failure probability.",
    "MCP's apparent perfect resilience (TCR=1.00 everywhere) is a small-sample artifact of n=3 trials; with n=10 at ε=0.50, we expect to observe at least 1-2 MCP failures, which would strengthen the paper's comparative claim by showing MCP degrades more gracefully rather than not at all."
  ],
  "next_noise_rates": [0.0, 0.1, 0.2, 0.3, 0.4, 0.5],
  "next_max_retries": [1, 3, 5, 10],
  "next_max_neg_rounds": [3],
  "next_trials": 10,
  "impl_suggestions": [
    {
      "description": "Add explicit session-level corruption detection: if cumulative noise events within a session exceed a threshold (e.g., 2 consecutive noisy messages), trigger a full session reset rather than a message-level retry. Currently retries appear to not engage under high-noise session corruption.",
      "file": "acp/agents/requesting.py",
      "type": "logic_change"
    },
    {
      "description": "Instrument retry counter to log WHY a retry was not triggered (e.g., 'session_corrupted_no_retry', 'parse_error_retry', 'timeout_retry') — this will confirm H2 about retry bypass and provide mechanistic evidence for the paper.",
      "file": "acp/agents/requesting.py",
      "type": "logic_change"
    },
    {
      "description": "Add a session health check after each message exchange: if the responding agent's session state hash diverges from the requesting agent's expected state, immediately flag for retry rather than continuing with corrupted state. This would make ACP's error recovery actually engage at high noise.",
      "file": "acp/session/manager.py",
      "type": "logic_change"
    },
    {
      "description": "Reduce ACP session negotiation verbosity for simple scenarios (user_profile_fetch, product_order_json) by adding a 'lightweight_session' mode that skips capability negotiation when task complexity is below a threshold — this would reduce the 4-6x token overhead at ε=0.00 and make the cost comparison fairer.",
      "file": "acp/agents/requesting.py",
      "type": "parameter_change"
    },
    {
      "description": "Add a 'session_corruption_rate' metric to output — count the number of sessions where state diverged vs. recovered — to distinguish between 'retry succeeded' and 'retry not triggered' failure modes in the results table.",
      "file": "acp/metrics/collector.py",
      "type": "logic_change"
    }
  ],
  "stop_condition": "continue",
  "confidence": "medium"
}
```
