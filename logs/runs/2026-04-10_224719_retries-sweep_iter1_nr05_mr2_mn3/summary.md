# Benchmark Run: 2026-04-10_224719_retries-sweep_iter1_nr05_mr2_mn3

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-10_224719_retries-sweep_iter1_nr05_mr2_mn3` |
| Date / Time | 2026-04-10 22:47:19 |
| Label | retries-sweep_iter1_nr05_mr2_mn3 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 3 |
| Noise rate (ε) | 0.5 |
| Noise seed base | 42 (seed = base + trial_index) |
| ACP max retries | 2 |
| ACP max negotiation rounds | 3 |
| MCP max retries | 2 |
| MCP helper agent | True |
| Scenarios | `product_order_json`, `user_profile_fetch`, `data_transform` |

## Task Completion Rate (TCR) — Overall

| Scenario | ACP TCR | MCP TCR | Δ (ACP − MCP) | Winner |
|---|---|---|---|---|
| `product_order_json` | 0.33 | 1.00 | -0.67 | **MCP** |
| `user_profile_fetch` | 0.67 | 1.00 | -0.33 | **MCP** |
| `data_transform` | 0.00 | 1.00 | -1.00 | **MCP** |
| **Mean** | **0.33** | **1.00** | **-0.67** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 3 | 1 | 2 | 0.00 | 0.50 |
| `product_order_json` | MCP | 3 | 2 | 1 | 1.00 | 1.00 |
| `user_profile_fetch` | ACP | 3 | 2 | 1 | 0.50 | 1.00 |
| `user_profile_fetch` | MCP | 3 | 2 | 1 | 1.00 | 1.00 |
| `data_transform` | ACP | 3 | 1 | 2 | 0.00 | 0.00 |
| `data_transform` | MCP | 3 | 3 | 0 | 1.00 | — |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 0.33 | 6.7 | 0.0 | 0.0 | 600 | 11.9 |
| `product_order_json` | MCP | 1.00 | 2.7 | 0.7 | — | 582 | 3.7 |
| `user_profile_fetch` | ACP | 0.67 | 8.7 | 0.0 | 0.0 | 764 | 10.2 |
| `user_profile_fetch` | MCP | 1.00 | 2.7 | 0.7 | — | 527 | 3.6 |
| `data_transform` | ACP | 0.00 | 7.3 | 0.3 | 0.3 | 952 | 20.8 |
| `data_transform` | MCP | 1.00 | 3.3 | 1.3 | — | 1449 | 6.3 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 600 | 582 | 1.0× |
| `user_profile_fetch` | 764 | 527 | 0.7× |
| `data_transform` | 952 | 1449 | 1.5× |
| **Mean** | **772** | **853** | **1.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 906 | 16.6 |
| 2 | FAIL | — | 3 | 0 | 0 | 7.2 |
| 3 | FAIL | ×1 | 8 | 0 | 894 | 11.9 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 341 | 4.1 |
| 2 | PASS | ×2 | 4 | 2 | 1062 | 5.0 |
| 3 | PASS | ×1 | 2 | 0 | 342 | 2.0 |

### user_profile_fetch / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 773 | 10.6 |
| 2 | FAIL | ×1 | 8 | 0 | 761 | 9.4 |
| 3 | PASS | ×1 | 9 | 0 | 759 | 10.5 |

### user_profile_fetch / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 296 | 2.0 |
| 2 | PASS | ×2 | 4 | 2 | 989 | 7.7 |
| 3 | PASS | ×1 | 2 | 0 | 296 | 0.9 |

### data_transform / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 10 | 1 | 1350 | 20.5 |
| 2 | FAIL | ×1 | 8 | 0 | 1506 | 26.3 |
| 3 | FAIL | — | 4 | 0 | 1 | 15.7 |

### data_transform / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 3 | 1 | 1220 | 5.5 |
| 2 | PASS | ×2 | 4 | 2 | 1888 | 7.1 |
| 3 | PASS | ×1 | 3 | 1 | 1239 | 6.3 |

## Failures

**product_order_json / ACP**
- trial 2: ABORTED [no noise]
- trial 3: ABORTED [noise×1]

**user_profile_fetch / ACP**
- trial 2: ABORTED [noise×1]

**data_transform / ACP**
- trial 1: ABORTED [no noise]
- trial 2: ABORTED [noise×1]
- trial 3: ABORTED [no noise]

