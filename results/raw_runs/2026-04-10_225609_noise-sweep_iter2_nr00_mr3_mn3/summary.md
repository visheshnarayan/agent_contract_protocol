# Benchmark Run: 2026-04-10_225609_noise-sweep_iter2_nr00_mr3_mn3

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-10_225609_noise-sweep_iter2_nr00_mr3_mn3` |
| Date / Time | 2026-04-10 22:56:09 |
| Label | noise-sweep_iter2_nr00_mr3_mn3 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 10 |
| Noise rate (ε) | 0.0 |
| Noise seed base | 42 (seed = base + trial_index) |
| ACP max retries | 3 |
| ACP max negotiation rounds | 3 |
| MCP max retries | 3 |
| MCP helper agent | True |
| Scenarios | `product_order_json`, `user_profile_fetch`, `data_transform` |

## Task Completion Rate (TCR) — Overall

| Scenario | ACP TCR | MCP TCR | Δ (ACP − MCP) | Winner |
|---|---|---|---|---|
| `product_order_json` | 0.70 | 1.00 | -0.30 | **MCP** |
| `user_profile_fetch` | 1.00 | 1.00 | +0.00 | Tied |
| `data_transform` | 0.10 | 1.00 | -0.90 | **MCP** |
| **Mean** | **0.60** | **1.00** | **-0.40** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 10 | 0 | 10 | — | 0.70 |
| `product_order_json` | MCP | 10 | 0 | 10 | — | 1.00 |
| `user_profile_fetch` | ACP | 10 | 0 | 10 | — | 1.00 |
| `user_profile_fetch` | MCP | 10 | 0 | 10 | — | 1.00 |
| `data_transform` | ACP | 10 | 0 | 10 | — | 0.10 |
| `data_transform` | MCP | 10 | 0 | 10 | — | 1.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 0.70 | 8.6 | 0.3 | 0.3 | 1014 | 15.0 |
| `product_order_json` | MCP | 1.00 | 2.0 | 0.0 | — | 341 | 2.3 |
| `user_profile_fetch` | ACP | 1.00 | 9.0 | 0.0 | 0.0 | 769 | 10.5 |
| `user_profile_fetch` | MCP | 1.00 | 2.0 | 0.0 | — | 296 | 0.9 |
| `data_transform` | ACP | 0.10 | 19.8 | 3.6 | 3.6 | 6866 | 30.6 |
| `data_transform` | MCP | 1.00 | 3.0 | 1.0 | — | 1240 | 4.0 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 1014 | 341 | 0.3× |
| `user_profile_fetch` | 769 | 296 | 0.4× |
| `data_transform` | 6866 | 1240 | 0.2× |
| **Mean** | **2883** | **626** | **0.2×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 4 | 0 | 1 | 9.2 |
| 2 | PASS | — | 13 | 1 | 2277 | 20.9 |
| 3 | FAIL | — | 6 | 0 | 1 | 13.2 |
| 4 | PASS | — | 9 | 0 | 890 | 14.1 |
| 5 | PASS | — | 13 | 1 | 2191 | 22.9 |
| 6 | PASS | — | 13 | 1 | 2142 | 21.8 |
| 7 | PASS | — | 9 | 0 | 883 | 15.7 |
| 8 | FAIL | — | 1 | 0 | 0 | 2.5 |
| 9 | PASS | — | 9 | 0 | 904 | 13.1 |
| 10 | PASS | — | 9 | 0 | 854 | 16.1 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 341 | 2.9 |
| 2 | PASS | — | 2 | 0 | 341 | 3.0 |
| 3 | PASS | — | 2 | 0 | 341 | 1.1 |
| 4 | PASS | — | 2 | 0 | 341 | 0.9 |
| 5 | PASS | — | 2 | 0 | 341 | 3.0 |
| 6 | PASS | — | 2 | 0 | 341 | 1.1 |
| 7 | PASS | — | 2 | 0 | 341 | 0.9 |
| 8 | PASS | — | 2 | 0 | 341 | 4.0 |
| 9 | PASS | — | 2 | 0 | 341 | 3.3 |
| 10 | PASS | — | 2 | 0 | 342 | 3.1 |

### user_profile_fetch / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 764 | 11.4 |
| 2 | PASS | — | 9 | 0 | 774 | 12.1 |
| 3 | PASS | — | 9 | 0 | 774 | 13.4 |
| 4 | PASS | — | 9 | 0 | 785 | 9.9 |
| 5 | PASS | — | 9 | 0 | 766 | 8.8 |
| 6 | PASS | — | 9 | 0 | 761 | 13.0 |
| 7 | PASS | — | 9 | 0 | 761 | 8.8 |
| 8 | PASS | — | 9 | 0 | 775 | 9.6 |
| 9 | PASS | — | 9 | 0 | 773 | 9.8 |
| 10 | PASS | — | 9 | 0 | 761 | 8.6 |

### user_profile_fetch / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 296 | 0.7 |
| 2 | PASS | — | 2 | 0 | 296 | 0.8 |
| 3 | PASS | — | 2 | 0 | 296 | 1.3 |
| 4 | PASS | — | 2 | 0 | 296 | 0.9 |
| 5 | PASS | — | 2 | 0 | 296 | 0.8 |
| 6 | PASS | — | 2 | 0 | 296 | 0.7 |
| 7 | PASS | — | 2 | 0 | 296 | 0.8 |
| 8 | PASS | — | 2 | 0 | 296 | 0.7 |
| 9 | PASS | — | 2 | 0 | 296 | 0.7 |
| 10 | PASS | — | 2 | 0 | 296 | 1.9 |

### data_transform / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 21 | 4 | 6734 | 26.7 |
| 2 | FAIL | — | 21 | 4 | 7803 | 33.0 |
| 3 | FAIL | — | 21 | 4 | 7681 | 29.6 |
| 4 | FAIL | — | 21 | 4 | 7735 | 37.7 |
| 5 | FAIL | — | 21 | 4 | 7532 | 29.3 |
| 6 | PASS | — | 9 | 0 | 1309 | 14.7 |
| 7 | FAIL | — | 21 | 4 | 7736 | 38.1 |
| 8 | FAIL | — | 21 | 4 | 7558 | 31.8 |
| 9 | FAIL | — | 21 | 4 | 7303 | 32.1 |
| 10 | FAIL | — | 21 | 4 | 7269 | 32.9 |

### data_transform / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 3 | 1 | 1317 | 4.4 |
| 2 | PASS | — | 3 | 1 | 1248 | 3.7 |
| 3 | PASS | — | 3 | 1 | 1235 | 3.6 |
| 4 | PASS | — | 3 | 1 | 1235 | 4.3 |
| 5 | PASS | — | 3 | 1 | 1237 | 5.4 |
| 6 | PASS | — | 3 | 1 | 1240 | 3.6 |
| 7 | PASS | — | 3 | 1 | 1212 | 3.6 |
| 8 | PASS | — | 3 | 1 | 1221 | 4.4 |
| 9 | PASS | — | 3 | 1 | 1235 | 3.7 |
| 10 | PASS | — | 3 | 1 | 1222 | 3.7 |

## Failures

**product_order_json / ACP**
- trial 1: ABORTED [no noise]
- trial 3: ABORTED [no noise]
- trial 8: ABORTED [no noise]

**data_transform / ACP**
- trial 1: ABORTED [no noise]
- trial 2: ABORTED [no noise]
- trial 3: ABORTED [no noise]
- trial 4: ABORTED [no noise]
- trial 5: ABORTED [no noise]
- trial 7: ABORTED [no noise]
- trial 8: ABORTED [no noise]
- trial 9: ABORTED [no noise]
- trial 10: ABORTED [no noise]

