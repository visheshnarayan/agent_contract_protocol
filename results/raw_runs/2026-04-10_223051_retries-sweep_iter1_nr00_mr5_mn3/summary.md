# Benchmark Run: 2026-04-10_223051_retries-sweep_iter1_nr00_mr5_mn3

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-10_223051_retries-sweep_iter1_nr00_mr5_mn3` |
| Date / Time | 2026-04-10 22:30:51 |
| Label | retries-sweep_iter1_nr00_mr5_mn3 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 3 |
| Noise rate (ε) | 0.0 |
| Noise seed base | 42 (seed = base + trial_index) |
| ACP max retries | 5 |
| ACP max negotiation rounds | 3 |
| MCP max retries | 5 |
| MCP helper agent | True |
| Scenarios | `product_order_json`, `user_profile_fetch`, `data_transform` |

## Task Completion Rate (TCR) — Overall

| Scenario | ACP TCR | MCP TCR | Δ (ACP − MCP) | Winner |
|---|---|---|---|---|
| `product_order_json` | 1.00 | 1.00 | +0.00 | Tied |
| `user_profile_fetch` | 0.33 | 1.00 | -0.67 | **MCP** |
| `data_transform` | 0.00 | 1.00 | -1.00 | **MCP** |
| **Mean** | **0.44** | **1.00** | **-0.56** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 3 | 0 | 3 | — | 1.00 |
| `product_order_json` | MCP | 3 | 0 | 3 | — | 1.00 |
| `user_profile_fetch` | ACP | 3 | 0 | 3 | — | 0.33 |
| `user_profile_fetch` | MCP | 3 | 0 | 3 | — | 1.00 |
| `data_transform` | ACP | 3 | 0 | 3 | — | 0.00 |
| `data_transform` | MCP | 3 | 0 | 3 | — | 1.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 1.00 | 10.3 | 0.3 | 0.3 | 1339 | 19.5 |
| `product_order_json` | MCP | 1.00 | 2.0 | 0.0 | — | 341 | 1.3 |
| `user_profile_fetch` | ACP | 0.33 | 3.7 | 0.0 | 0.0 | 254 | 5.5 |
| `user_profile_fetch` | MCP | 1.00 | 2.0 | 0.0 | — | 296 | 2.0 |
| `data_transform` | ACP | 0.00 | 14.3 | 2.3 | 2.3 | 4162 | 31.9 |
| `data_transform` | MCP | 1.00 | 3.0 | 1.0 | — | 1228 | 5.2 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 1339 | 341 | 0.3× |
| `user_profile_fetch` | 254 | 296 | 1.2× |
| `data_transform` | 4162 | 1228 | 0.3× |
| **Mean** | **1918** | **622** | **0.3×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 13 | 1 | 2188 | 24.8 |
| 2 | PASS | — | 9 | 0 | 892 | 15.8 |
| 3 | PASS | — | 9 | 0 | 936 | 18.0 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 341 | 0.9 |
| 2 | PASS | — | 2 | 0 | 341 | 2.0 |
| 3 | PASS | — | 2 | 0 | 341 | 1.0 |

### user_profile_fetch / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 761 | 11.4 |
| 2 | FAIL | — | 1 | 0 | 0 | 2.6 |
| 3 | FAIL | — | 1 | 0 | 0 | 2.4 |

### user_profile_fetch / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 296 | 1.0 |
| 2 | PASS | — | 2 | 0 | 296 | 2.9 |
| 3 | PASS | — | 2 | 0 | 296 | 2.1 |

### data_transform / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 4 | 0 | 1 | 12.8 |
| 2 | FAIL | — | 10 | 1 | 1307 | 25.0 |
| 3 | FAIL | — | 29 | 6 | 11178 | 57.8 |

### data_transform / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 3 | 1 | 1223 | 6.5 |
| 2 | PASS | — | 3 | 1 | 1234 | 4.7 |
| 3 | PASS | — | 3 | 1 | 1228 | 4.4 |

## Failures

**user_profile_fetch / ACP**
- trial 2: ABORTED [no noise]
- trial 3: ABORTED [no noise]

**data_transform / ACP**
- trial 1: ABORTED [no noise]
- trial 2: ABORTED [no noise]
- trial 3: ABORTED [no noise]

