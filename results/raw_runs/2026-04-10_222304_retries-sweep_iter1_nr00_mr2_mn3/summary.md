# Benchmark Run: 2026-04-10_222304_retries-sweep_iter1_nr00_mr2_mn3

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-10_222304_retries-sweep_iter1_nr00_mr2_mn3` |
| Date / Time | 2026-04-10 22:23:04 |
| Label | retries-sweep_iter1_nr00_mr2_mn3 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 3 |
| Noise rate (ε) | 0.0 |
| Noise seed base | 42 (seed = base + trial_index) |
| ACP max retries | 2 |
| ACP max negotiation rounds | 3 |
| MCP max retries | 2 |
| MCP helper agent | True |
| Scenarios | `product_order_json`, `user_profile_fetch`, `data_transform` |

## Task Completion Rate (TCR) — Overall

| Scenario | ACP TCR | MCP TCR | Δ (ACP − MCP) | Winner |
|---|---|---|---|---|
| `product_order_json` | 0.67 | 1.00 | -0.33 | **MCP** |
| `user_profile_fetch` | 1.00 | 1.00 | +0.00 | Tied |
| `data_transform` | 0.33 | 1.00 | -0.67 | **MCP** |
| **Mean** | **0.67** | **1.00** | **-0.33** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 3 | 0 | 3 | — | 0.67 |
| `product_order_json` | MCP | 3 | 0 | 3 | — | 1.00 |
| `user_profile_fetch` | ACP | 3 | 0 | 3 | — | 1.00 |
| `user_profile_fetch` | MCP | 3 | 0 | 3 | — | 1.00 |
| `data_transform` | ACP | 3 | 0 | 3 | — | 0.33 |
| `data_transform` | MCP | 3 | 0 | 3 | — | 1.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 0.67 | 13.0 | 1.3 | 1.3 | 2236 | 17.6 |
| `product_order_json` | MCP | 1.00 | 2.0 | 0.0 | — | 341 | 0.8 |
| `user_profile_fetch` | ACP | 1.00 | 9.0 | 0.0 | 0.0 | 774 | 9.5 |
| `user_profile_fetch` | MCP | 1.00 | 2.0 | 0.0 | — | 296 | 0.9 |
| `data_transform` | ACP | 0.33 | 14.3 | 2.0 | 2.0 | 3995 | 28.7 |
| `data_transform` | MCP | 1.00 | 3.0 | 1.0 | — | 1242 | 6.2 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 2236 | 341 | 0.2× |
| `user_profile_fetch` | 774 | 296 | 0.4× |
| `data_transform` | 3995 | 1242 | 0.3× |
| **Mean** | **2335** | **626** | **0.3×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 13 | 1 | 2244 | 17.1 |
| 2 | FAIL | — | 17 | 3 | 3561 | 24.7 |
| 3 | PASS | — | 9 | 0 | 902 | 10.9 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 341 | 0.9 |
| 2 | PASS | — | 2 | 0 | 341 | 0.7 |
| 3 | PASS | — | 2 | 0 | 341 | 0.7 |

### user_profile_fetch / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 773 | 9.2 |
| 2 | PASS | — | 9 | 0 | 766 | 9.8 |
| 3 | PASS | — | 9 | 0 | 784 | 9.4 |

### user_profile_fetch / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 296 | 0.9 |
| 2 | PASS | — | 2 | 0 | 296 | 0.8 |
| 3 | PASS | — | 2 | 0 | 296 | 1.0 |

### data_transform / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 17 | 3 | 5408 | 25.7 |
| 2 | FAIL | — | 17 | 3 | 5122 | 38.3 |
| 3 | PASS | — | 9 | 0 | 1455 | 22.1 |

### data_transform / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 3 | 1 | 1246 | 7.0 |
| 2 | PASS | — | 3 | 1 | 1248 | 6.7 |
| 3 | PASS | — | 3 | 1 | 1233 | 5.1 |

## Failures

**product_order_json / ACP**
- trial 2: ABORTED [no noise]

**data_transform / ACP**
- trial 1: ABORTED [no noise]
- trial 2: ABORTED [no noise]

