# Benchmark Run: 2026-04-10_223051_noise-sweep_iter1_nr02_mr3_mn3

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-10_223051_noise-sweep_iter1_nr02_mr3_mn3` |
| Date / Time | 2026-04-10 22:30:51 |
| Label | noise-sweep_iter1_nr02_mr3_mn3 |
| Backend | anthropic |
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
| `product_order_json` | 1.00 | 1.00 | +0.00 | Tied |
| `user_profile_fetch` | 1.00 | 1.00 | +0.00 | Tied |
| `data_transform` | 0.33 | 1.00 | -0.67 | **MCP** |
| **Mean** | **0.78** | **1.00** | **-0.22** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 3 | 2 | 1 | 1.00 | 1.00 |
| `product_order_json` | MCP | 3 | 1 | 2 | 1.00 | 1.00 |
| `user_profile_fetch` | ACP | 3 | 1 | 2 | 1.00 | 1.00 |
| `user_profile_fetch` | MCP | 3 | 1 | 2 | 1.00 | 1.00 |
| `data_transform` | ACP | 3 | 2 | 1 | 0.50 | 0.00 |
| `data_transform` | MCP | 3 | 2 | 1 | 1.00 | 1.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 1.00 | 13.0 | 1.0 | 1.0 | 2186 | 25.0 |
| `product_order_json` | MCP | 1.00 | 2.3 | 0.3 | — | 467 | 1.7 |
| `user_profile_fetch` | ACP | 1.00 | 10.3 | 0.3 | 0.3 | 1096 | 12.9 |
| `user_profile_fetch` | MCP | 1.00 | 2.3 | 0.3 | — | 417 | 2.8 |
| `data_transform` | ACP | 0.33 | 16.7 | 2.3 | 2.3 | 5435 | 43.2 |
| `data_transform` | MCP | 1.00 | 3.0 | 1.0 | — | 1234 | 4.9 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 2186 | 467 | 0.2× |
| `user_profile_fetch` | 1096 | 417 | 0.4× |
| `data_transform` | 5435 | 1234 | 0.2× |
| **Mean** | **2906** | **706** | **0.2×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 13 | 1 | 2174 | 25.8 |
| 2 | PASS | ×1 | 13 | 1 | 1986 | 19.5 |
| 3 | PASS | — | 13 | 1 | 2399 | 29.6 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 341 | 2.0 |
| 2 | PASS | ×1 | 3 | 1 | 719 | 2.3 |
| 3 | PASS | — | 2 | 0 | 341 | 0.8 |

### user_profile_fetch / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 776 | 11.8 |
| 2 | PASS | ×1 | 13 | 1 | 1752 | 16.0 |
| 3 | PASS | — | 9 | 0 | 760 | 10.9 |

### user_profile_fetch / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 296 | 2.0 |
| 2 | PASS | ×1 | 3 | 1 | 660 | 4.0 |
| 3 | PASS | — | 2 | 0 | 296 | 2.4 |

### data_transform / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 13 | 1 | 3503 | 35.9 |
| 2 | FAIL | ×2 | 21 | 4 | 7593 | 53.2 |
| 3 | FAIL | — | 16 | 2 | 5208 | 40.6 |

### data_transform / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 3 | 1 | 1241 | 4.5 |
| 2 | PASS | ×1 | 3 | 1 | 1235 | 3.6 |
| 3 | PASS | — | 3 | 1 | 1225 | 6.6 |

## Failures

**data_transform / ACP**
- trial 2: ABORTED [noise×2]
- trial 3: ABORTED [no noise]

