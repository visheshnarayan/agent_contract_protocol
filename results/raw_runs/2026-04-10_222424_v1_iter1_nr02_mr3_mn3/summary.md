# Benchmark Run: 2026-04-10_222424_v1_iter1_nr02_mr3_mn3

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-10_222424_v1_iter1_nr02_mr3_mn3` |
| Date / Time | 2026-04-10 22:24:24 |
| Label | v1_iter1_nr02_mr3_mn3 |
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

## Task Completion Rate (TCR) — Overall

| Scenario | ACP TCR | MCP TCR | Δ (ACP − MCP) | Winner |
|---|---|---|---|---|
| `product_order_json` | 1.00 | 0.00 | +1.00 | **ACP** |
| `user_profile_fetch` | 1.00 | 0.00 | +1.00 | **ACP** |
| `data_transform` | 1.00 | 0.00 | +1.00 | **ACP** |
| **Mean** | **1.00** | **0.00** | **+1.00** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 3 | 1 | 2 | 1.00 | 1.00 |
| `product_order_json` | MCP | 3 | 3 | 0 | 0.00 | — |
| `user_profile_fetch` | ACP | 3 | 2 | 1 | 1.00 | 1.00 |
| `user_profile_fetch` | MCP | 3 | 3 | 0 | 0.00 | — |
| `data_transform` | ACP | 3 | 1 | 2 | 1.00 | 1.00 |
| `data_transform` | MCP | 3 | 3 | 0 | 0.00 | — |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 1.00 | 9.0 | 0.0 | 0.0 | 668 | 39.9 |
| `product_order_json` | MCP | 0.00 | 6.0 | 3.0 | — | 5144 | 148.8 |
| `user_profile_fetch` | ACP | 1.00 | 13.0 | 1.0 | 1.0 | 1295 | 54.4 |
| `user_profile_fetch` | MCP | 0.00 | 6.0 | 3.0 | — | 4029 | 107.8 |
| `data_transform` | ACP | 1.00 | 10.3 | 0.3 | 0.3 | 1227 | 63.3 |
| `data_transform` | MCP | 0.00 | 6.0 | 3.0 | — | 6121 | 162.0 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 668 | 5144 | 7.7× |
| `user_profile_fetch` | 1295 | 4029 | 3.1× |
| `data_transform` | 1227 | 6121 | 5.0× |
| **Mean** | **1063** | **5098** | **4.8×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 682 | 41.5 |
| 2 | PASS | ×1 | 9 | 0 | 672 | 42.6 |
| 3 | PASS | — | 9 | 0 | 650 | 35.7 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | ×1 | 6 | 3 | 4906 | 139.9 |
| 2 | FAIL | ×2 | 6 | 3 | 5749 | 177.7 |
| 3 | FAIL | ×1 | 6 | 3 | 4776 | 128.8 |

### user_profile_fetch / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 2656 | 100.4 |
| 2 | PASS | ×1 | 9 | 0 | 605 | 30.0 |
| 3 | PASS | — | 9 | 0 | 623 | 32.6 |

### user_profile_fetch / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | ×1 | 6 | 3 | 4293 | 119.0 |
| 2 | FAIL | ×2 | 6 | 3 | 3757 | 96.8 |
| 3 | FAIL | ×1 | 6 | 3 | 4038 | 107.6 |

### data_transform / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 863 | 52.1 |
| 2 | PASS | ×1 | 13 | 1 | 1953 | 88.6 |
| 3 | PASS | — | 9 | 0 | 865 | 49.2 |

### data_transform / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | ×1 | 6 | 3 | 6371 | 175.4 |
| 2 | FAIL | ×2 | 6 | 3 | 6643 | 187.3 |
| 3 | FAIL | ×1 | 6 | 3 | 5348 | 123.2 |

## Failures

**product_order_json / MCP**
- trial 1: FAILED [noise×1]
- trial 2: FAILED [noise×2]
- trial 3: FAILED [noise×1]

**user_profile_fetch / MCP**
- trial 1: FAILED [noise×1]
- trial 2: FAILED [noise×2]
- trial 3: FAILED [noise×1]

**data_transform / MCP**
- trial 1: FAILED [noise×1]
- trial 2: FAILED [noise×2]
- trial 3: FAILED [noise×1]

