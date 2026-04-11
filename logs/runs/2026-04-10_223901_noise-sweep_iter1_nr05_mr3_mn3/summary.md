# Benchmark Run: 2026-04-10_223901_noise-sweep_iter1_nr05_mr3_mn3

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-10_223901_noise-sweep_iter1_nr05_mr3_mn3` |
| Date / Time | 2026-04-10 22:39:01 |
| Label | noise-sweep_iter1_nr05_mr3_mn3 |
| Backend | anthropic |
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
| `product_order_json` | 0.33 | 1.00 | -0.67 | **MCP** |
| `user_profile_fetch` | 0.33 | 1.00 | -0.67 | **MCP** |
| `data_transform` | 0.33 | 1.00 | -0.67 | **MCP** |
| **Mean** | **0.33** | **1.00** | **-0.67** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 3 | 0 | 3 | — | 0.33 |
| `product_order_json` | MCP | 3 | 2 | 1 | 1.00 | 1.00 |
| `user_profile_fetch` | ACP | 3 | 1 | 2 | 1.00 | 0.00 |
| `user_profile_fetch` | MCP | 3 | 2 | 1 | 1.00 | 1.00 |
| `data_transform` | ACP | 3 | 3 | 0 | 0.33 | — |
| `data_transform` | MCP | 3 | 3 | 0 | 1.00 | — |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 0.33 | 4.7 | 0.0 | 0.0 | 308 | 7.8 |
| `product_order_json` | MCP | 1.00 | 2.7 | 0.7 | — | 581 | 2.0 |
| `user_profile_fetch` | ACP | 0.33 | 3.7 | 0.0 | 0.0 | 258 | 5.0 |
| `user_profile_fetch` | MCP | 1.00 | 2.3 | 0.3 | — | 417 | 2.1 |
| `data_transform` | ACP | 0.33 | 21.0 | 3.7 | 3.7 | 7107 | 46.4 |
| `data_transform` | MCP | 1.00 | 3.3 | 1.3 | — | 1451 | 5.5 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 308 | 581 | 1.9× |
| `user_profile_fetch` | 258 | 417 | 1.6× |
| `data_transform` | 7107 | 1451 | 0.2× |
| **Mean** | **2558** | **817** | **0.3×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 923 | 10.9 |
| 2 | FAIL | — | 4 | 0 | 1 | 10.0 |
| 3 | FAIL | — | 1 | 0 | 0 | 2.3 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 341 | 1.9 |
| 2 | PASS | ×2 | 4 | 2 | 1062 | 3.1 |
| 3 | PASS | ×1 | 2 | 0 | 341 | 1.1 |

### user_profile_fetch / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 1 | 0 | 0 | 2.3 |
| 2 | FAIL | — | 1 | 0 | 0 | 2.4 |
| 3 | PASS | ×1 | 9 | 0 | 775 | 10.3 |

### user_profile_fetch / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 296 | 1.7 |
| 2 | PASS | ×2 | 3 | 1 | 660 | 2.3 |
| 3 | PASS | ×1 | 2 | 0 | 296 | 2.1 |

### data_transform / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | ×2 | 21 | 4 | 7391 | 51.7 |
| 2 | PASS | ×2 | 21 | 3 | 6518 | 35.0 |
| 3 | FAIL | ×3 | 21 | 4 | 7413 | 52.5 |

### data_transform / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 3 | 1 | 1219 | 4.4 |
| 2 | PASS | ×2 | 4 | 2 | 1894 | 8.3 |
| 3 | PASS | ×1 | 3 | 1 | 1240 | 4.0 |

## Failures

**product_order_json / ACP**
- trial 2: ABORTED [no noise]
- trial 3: ABORTED [no noise]

**user_profile_fetch / ACP**
- trial 1: ABORTED [no noise]
- trial 2: ABORTED [no noise]

**data_transform / ACP**
- trial 1: ABORTED [noise×2]
- trial 3: ABORTED [noise×3]

