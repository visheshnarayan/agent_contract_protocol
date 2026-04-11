# Benchmark Run: 2026-04-10_224215_retries-sweep_iter1_nr02_mr5_mn3

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-10_224215_retries-sweep_iter1_nr02_mr5_mn3` |
| Date / Time | 2026-04-10 22:42:15 |
| Label | retries-sweep_iter1_nr02_mr5_mn3 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 3 |
| Noise rate (ε) | 0.2 |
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
| `user_profile_fetch` | 1.00 | 1.00 | +0.00 | Tied |
| `data_transform` | 0.00 | 1.00 | -1.00 | **MCP** |
| **Mean** | **0.67** | **1.00** | **-0.33** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 3 | 1 | 2 | 1.00 | 1.00 |
| `product_order_json` | MCP | 3 | 1 | 2 | 1.00 | 1.00 |
| `user_profile_fetch` | ACP | 3 | 1 | 2 | 1.00 | 1.00 |
| `user_profile_fetch` | MCP | 3 | 1 | 2 | 1.00 | 1.00 |
| `data_transform` | ACP | 3 | 3 | 0 | 0.00 | — |
| `data_transform` | MCP | 3 | 2 | 1 | 1.00 | 1.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 1.00 | 13.0 | 1.0 | 1.0 | 2127 | 18.8 |
| `product_order_json` | MCP | 1.00 | 2.3 | 0.3 | — | 467 | 1.3 |
| `user_profile_fetch` | ACP | 1.00 | 10.3 | 0.3 | 0.3 | 1090 | 9.8 |
| `user_profile_fetch` | MCP | 1.00 | 2.3 | 0.3 | — | 406 | 1.2 |
| `data_transform` | ACP | 0.00 | 29.0 | 6.0 | 6.0 | 11754 | 64.8 |
| `data_transform` | MCP | 1.00 | 3.0 | 1.0 | — | 1270 | 5.2 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 2127 | 467 | 0.2× |
| `user_profile_fetch` | 1090 | 406 | 0.4× |
| `data_transform` | 11754 | 1270 | 0.1× |
| **Mean** | **4990** | **714** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 900 | 17.9 |
| 2 | PASS | ×1 | 17 | 2 | 3296 | 21.6 |
| 3 | PASS | — | 13 | 1 | 2186 | 17.0 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 342 | 1.0 |
| 2 | PASS | ×1 | 3 | 1 | 717 | 1.9 |
| 3 | PASS | — | 2 | 0 | 341 | 0.9 |

### user_profile_fetch / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 764 | 9.0 |
| 2 | PASS | ×1 | 13 | 1 | 1764 | 12.3 |
| 3 | PASS | — | 9 | 0 | 741 | 8.0 |

### user_profile_fetch / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 296 | 0.7 |
| 2 | PASS | ×1 | 3 | 1 | 626 | 1.6 |
| 3 | PASS | — | 2 | 0 | 296 | 1.1 |

### data_transform / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | ×1 | 29 | 6 | 12484 | 63.5 |
| 2 | FAIL | ×3 | 29 | 6 | 11871 | 77.6 |
| 3 | FAIL | ×3 | 29 | 6 | 10907 | 53.4 |

### data_transform / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 3 | 1 | 1224 | 4.4 |
| 2 | PASS | ×1 | 3 | 1 | 1351 | 6.7 |
| 3 | PASS | — | 3 | 1 | 1236 | 4.4 |

## Failures

**data_transform / ACP**
- trial 1: ABORTED [noise×1]
- trial 2: ABORTED [noise×3]
- trial 3: ABORTED [noise×3]

