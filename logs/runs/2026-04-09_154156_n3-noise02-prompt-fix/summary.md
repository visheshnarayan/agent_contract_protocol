# Benchmark Run: 2026-04-09_154156_n3-noise02-prompt-fix

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-09_154156_n3-noise02-prompt-fix` |
| Date / Time | 2026-04-09 15:41:56 |
| Label | n3-noise02-prompt-fix |
| Backend | lm_studio |
| Model | backend default |
| Trials per (scenario × protocol) | 3 |
| Noise rate (ε) | 0.2 |
| Noise seed base | 42 (seed = base + trial_index) |
| ACP max retries | 3 |
| ACP max negotiation rounds | 3 |
| MCP max retries | 3 |
| MCP helper agent | True |
| Scenarios | `product_order_json`, `user_profile_fetch`, `data_transform` |
| Note | First run after fixing evaluate_interpretation over-rejection prompt. Negotiation now approves on round 1 in the common case. |

## Task Completion Rate (TCR)

| Scenario | ACP TCR | MCP TCR | Δ (ACP − MCP) | Winner |
|---|---|---|---|---|
| `product_order_json` | 1.00 | 0.00 | +1.00 | **ACP** |
| `user_profile_fetch` | 0.67 | 0.33 | +0.34 | **ACP** |
| `data_transform` | 1.00 | 0.00 | +1.00 | **ACP** |
| **Mean** | **0.89** | **0.11** | **+0.78** | |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 1.00 | 9.0 | 0.0 | 0.0 | 719 | 41.0 |
| `product_order_json` | MCP | 0.00 | 6.0 | 3.0 | — | 4900 | 133.9 |
| `user_profile_fetch` | ACP | 0.67 | 14.3 | 1.7 | 1.7 | 1645 | 66.6 |
| `user_profile_fetch` | MCP | 0.33 | 5.3 | 2.7 | — | 3566 | 93.8 |
| `data_transform` | ACP | 1.00 | 9.0 | 0.0 | 0.0 | 936 | 54.5 |
| `data_transform` | MCP | 0.00 | 6.0 | 3.0 | — | 6532 | 187.1 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 719 | 4900 | 6.8× |
| `user_profile_fetch` | 1645 | 3566 | 2.2× |
| `data_transform` | 936 | 6532 | 7.0× |
| **Mean** | **1100** | **5000** | **5.5×** |

## Failures

**user_profile_fetch / ACP**
- trial 2: ABORTED

**product_order_json / MCP**
- trial 1: FAILED
- trial 2: FAILED
- trial 3: FAILED

**user_profile_fetch / MCP**
- trial 2: FAILED
- trial 3: FAILED

**data_transform / MCP**
- trial 1: FAILED
- trial 2: FAILED
- trial 3: FAILED
