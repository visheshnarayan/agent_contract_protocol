# Benchmark Run: 2026-04-11_002930_noise-sweep_iter2_nr00_mr10_mn3

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-11_002930_noise-sweep_iter2_nr00_mr10_mn3` |
| Date / Time | 2026-04-11 00:29:30 |
| Label | noise-sweep_iter2_nr00_mr10_mn3 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 10 |
| Noise rate (ε) | 0.0 |
| Noise seed base | 42 (seed = base + trial_index) |
| ACP max retries | 10 |
| ACP max negotiation rounds | 3 |
| MCP max retries | 10 |
| MCP helper agent | True |
| Scenarios | `product_order_json`, `user_profile_fetch`, `data_transform` |

## Task Completion Rate (TCR) — Overall

| Scenario | ACP TCR | MCP TCR | Δ (ACP − MCP) | Winner |
|---|---|---|---|---|
| `product_order_json` | 0.90 | 1.00 | -0.10 | **MCP** |
| `user_profile_fetch` | 1.00 | 1.00 | +0.00 | Tied |
| `data_transform` | 0.10 | 1.00 | -0.90 | **MCP** |
| **Mean** | **0.67** | **1.00** | **-0.33** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 10 | 0 | 10 | — | 0.90 |
| `product_order_json` | MCP | 10 | 0 | 10 | — | 1.00 |
| `user_profile_fetch` | ACP | 10 | 0 | 10 | — | 1.00 |
| `user_profile_fetch` | MCP | 10 | 0 | 10 | — | 1.00 |
| `data_transform` | ACP | 10 | 0 | 10 | — | 0.10 |
| `data_transform` | MCP | 10 | 0 | 10 | — | 1.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 0.90 | 17.0 | 2.1 | 2.1 | 6013 | 34.8 |
| `product_order_json` | MCP | 1.00 | 2.0 | 0.0 | — | 341 | 1.1 |
| `user_profile_fetch` | ACP | 1.00 | 9.0 | 0.0 | 0.0 | 774 | 9.5 |
| `user_profile_fetch` | MCP | 1.00 | 2.0 | 0.0 | — | 296 | 0.9 |
| `data_transform` | ACP | 0.10 | 45.8 | 10.1 | 10.1 | 20278 | 323.7 |
| `data_transform` | MCP | 1.00 | 3.0 | 1.0 | — | 1252 | 3.9 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 6013 | 341 | 0.1× |
| `user_profile_fetch` | 774 | 296 | 0.4× |
| `data_transform` | 20278 | 1252 | 0.1× |
| **Mean** | **9022** | **630** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 13 | 1 | 2234 | 17.8 |
| 2 | PASS | — | 29 | 5 | 9769 | 60.4 |
| 3 | FAIL | — | 49 | 11 | 36522 | 160.8 |
| 4 | PASS | — | 9 | 0 | 888 | 11.3 |
| 5 | PASS | — | 13 | 1 | 2192 | 17.4 |
| 6 | PASS | — | 13 | 1 | 2221 | 19.1 |
| 7 | PASS | — | 13 | 1 | 2244 | 19.4 |
| 8 | PASS | — | 13 | 1 | 2282 | 20.6 |
| 9 | PASS | — | 9 | 0 | 886 | 9.9 |
| 10 | PASS | — | 9 | 0 | 893 | 11.5 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 341 | 1.0 |
| 2 | PASS | — | 2 | 0 | 341 | 1.0 |
| 3 | PASS | — | 2 | 0 | 341 | 1.0 |
| 4 | PASS | — | 2 | 0 | 341 | 1.7 |
| 5 | PASS | — | 2 | 0 | 341 | 1.4 |
| 6 | PASS | — | 2 | 0 | 341 | 0.9 |
| 7 | PASS | — | 2 | 0 | 341 | 0.9 |
| 8 | PASS | — | 2 | 0 | 341 | 0.8 |
| 9 | PASS | — | 2 | 0 | 342 | 0.8 |
| 10 | PASS | — | 2 | 0 | 341 | 1.0 |

### user_profile_fetch / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 771 | 9.9 |
| 2 | PASS | — | 9 | 0 | 815 | 10.2 |
| 3 | PASS | — | 9 | 0 | 770 | 10.7 |
| 4 | PASS | — | 9 | 0 | 764 | 8.9 |
| 5 | PASS | — | 9 | 0 | 766 | 8.9 |
| 6 | PASS | — | 9 | 0 | 764 | 8.7 |
| 7 | PASS | — | 9 | 0 | 771 | 10.7 |
| 8 | PASS | — | 9 | 0 | 775 | 10.1 |
| 9 | PASS | — | 9 | 0 | 771 | 8.8 |
| 10 | PASS | — | 9 | 0 | 773 | 8.6 |

### user_profile_fetch / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 296 | 0.8 |
| 2 | PASS | — | 2 | 0 | 296 | 0.8 |
| 3 | PASS | — | 2 | 0 | 296 | 1.1 |
| 4 | PASS | — | 2 | 0 | 296 | 0.9 |
| 5 | PASS | — | 2 | 0 | 296 | 1.0 |
| 6 | PASS | — | 2 | 0 | 296 | 1.1 |
| 7 | PASS | — | 2 | 0 | 296 | 0.9 |
| 8 | PASS | — | 2 | 0 | 296 | 0.7 |
| 9 | PASS | — | 2 | 0 | 296 | 1.0 |
| 10 | PASS | — | 2 | 0 | 296 | 0.9 |

### data_transform / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 49 | 11 | 21972 | 70.2 |
| 2 | FAIL | — | 49 | 11 | 20427 | 59.9 |
| 3 | FAIL | — | 49 | 11 | 23381 | 871.1 |
| 4 | FAIL | — | 49 | 11 | 20433 | 61.9 |
| 5 | FAIL | — | 49 | 11 | 22631 | 1834.2 |
| 6 | FAIL | — | 49 | 11 | 21566 | 73.6 |
| 7 | FAIL | — | 49 | 11 | 22081 | 75.7 |
| 8 | FAIL | — | 49 | 11 | 24071 | 93.7 |
| 9 | PASS | — | 17 | 2 | 5334 | 26.2 |
| 10 | FAIL | — | 49 | 11 | 20887 | 71.0 |

### data_transform / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 3 | 1 | 1226 | 4.0 |
| 2 | PASS | — | 3 | 1 | 1351 | 4.6 |
| 3 | PASS | — | 3 | 1 | 1235 | 3.5 |
| 4 | PASS | — | 3 | 1 | 1238 | 4.1 |
| 5 | PASS | — | 3 | 1 | 1212 | 3.5 |
| 6 | PASS | — | 3 | 1 | 1236 | 3.7 |
| 7 | PASS | — | 3 | 1 | 1231 | 3.5 |
| 8 | PASS | — | 3 | 1 | 1350 | 4.8 |
| 9 | PASS | — | 3 | 1 | 1235 | 3.5 |
| 10 | PASS | — | 3 | 1 | 1211 | 3.6 |

## Failures

**product_order_json / ACP**
- trial 3: ABORTED [no noise]

**data_transform / ACP**
- trial 1: ABORTED [no noise]
- trial 2: ABORTED [no noise]
- trial 3: ABORTED [no noise]
- trial 4: ABORTED [no noise]
- trial 5: ABORTED [no noise]
- trial 6: ABORTED [no noise]
- trial 7: ABORTED [no noise]
- trial 8: ABORTED [no noise]
- trial 10: ABORTED [no noise]

