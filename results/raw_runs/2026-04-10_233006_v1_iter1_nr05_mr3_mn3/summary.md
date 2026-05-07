# Benchmark Run: 2026-04-10_233006_v1_iter1_nr05_mr3_mn3

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-10_233006_v1_iter1_nr05_mr3_mn3` |
| Date / Time | 2026-04-10 23:30:06 |
| Label | v1_iter1_nr05_mr3_mn3 |
| Backend | lm_studio |
| Model | backend default |
| Trials per (scenario × protocol) | 3 |
| Noise rate (ε) | 0.5 |
| Noise seed base | 42 (seed = base + trial_index) |
| ACP max retries | 3 |
| ACP max negotiation rounds | 3 |
| MCP max retries | 3 |
| MCP helper agent | True |
| Scenarios | `product_order_json`, `user_profile_fetch`, `data_transform` |

## Task Completion Rate (TCR) — Overall

| Scenario | ACP TCR | MCP TCR | Δ (ACP − MCP) | Winner |
|---|---|---|---|---|
| `product_order_json` | 0.67 | 0.67 | +0.00 | Tied |
| `user_profile_fetch` | 0.67 | 0.67 | +0.00 | Tied |
| `data_transform` | 1.00 | 0.33 | +0.67 | **ACP** |
| **Mean** | **0.78** | **0.56** | **+0.22** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 3 | 2 | 1 | 0.50 | 1.00 |
| `product_order_json` | MCP | 3 | 3 | 0 | 0.67 | — |
| `user_profile_fetch` | ACP | 3 | 2 | 1 | 0.50 | 1.00 |
| `user_profile_fetch` | MCP | 3 | 3 | 0 | 0.67 | — |
| `data_transform` | ACP | 3 | 2 | 1 | 1.00 | 1.00 |
| `data_transform` | MCP | 3 | 3 | 0 | 0.33 | — |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 0.67 | 13.0 | 1.3 | 1.3 | 1513 | 67.3 |
| `product_order_json` | MCP | 0.67 | 5.0 | 2.7 | — | 3861 | 404.7 |
| `user_profile_fetch` | ACP | 0.67 | 13.0 | 1.3 | 1.3 | 1385 | 322.7 |
| `user_profile_fetch` | MCP | 0.67 | 4.3 | 2.0 | — | 2415 | 220.5 |
| `data_transform` | ACP | 1.00 | 11.7 | 0.7 | 0.7 | 1625 | 204.9 |
| `data_transform` | MCP | 0.33 | 5.7 | 3.0 | — | 6077 | 178.5 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 1513 | 3861 | 2.6× |
| `user_profile_fetch` | 1385 | 2415 | 1.7× |
| `data_transform` | 1625 | 6077 | 3.7× |
| **Mean** | **1508** | **4118** | **2.7×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 682 | 39.0 |
| 2 | PASS | ×1 | 9 | 0 | 718 | 38.3 |
| 3 | FAIL | ×3 | 21 | 4 | 3140 | 124.7 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×2 | 4 | 2 | 3281 | 97.5 |
| 2 | FAIL | ×2 | 6 | 3 | 4417 | 114.8 |
| 3 | PASS | ×3 | 5 | 3 | 3884 | 1001.8 |

### user_profile_fetch / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 642 | 33.5 |
| 2 | PASS | ×1 | 9 | 0 | 663 | 353.2 |
| 3 | FAIL | ×4 | 21 | 4 | 2849 | 581.4 |

### user_profile_fetch / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | ×2 | 6 | 3 | 3953 | 142.1 |
| 2 | PASS | ×2 | 3 | 1 | 1237 | 468.0 |
| 3 | PASS | ×2 | 4 | 2 | 2056 | 51.2 |

### data_transform / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 890 | 61.3 |
| 2 | PASS | ×1 | 9 | 0 | 917 | 429.6 |
| 3 | PASS | ×3 | 17 | 2 | 3067 | 123.7 |

### data_transform / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×3 | 5 | 3 | 5185 | 150.1 |
| 2 | FAIL | ×2 | 6 | 3 | 6421 | 181.0 |
| 3 | FAIL | ×3 | 6 | 3 | 6624 | 204.4 |

## Failures

**product_order_json / ACP**
- trial 3: ABORTED [noise×3]

**product_order_json / MCP**
- trial 2: FAILED [noise×2]

**user_profile_fetch / ACP**
- trial 3: ABORTED [noise×4]

**user_profile_fetch / MCP**
- trial 1: FAILED [noise×2]

**data_transform / MCP**
- trial 2: FAILED [noise×2]
- trial 3: FAILED [noise×3]

