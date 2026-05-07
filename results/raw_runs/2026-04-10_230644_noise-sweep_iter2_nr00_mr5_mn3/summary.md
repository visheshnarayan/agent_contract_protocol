# Benchmark Run: 2026-04-10_230644_noise-sweep_iter2_nr00_mr5_mn3

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-10_230644_noise-sweep_iter2_nr00_mr5_mn3` |
| Date / Time | 2026-04-10 23:06:44 |
| Label | noise-sweep_iter2_nr00_mr5_mn3 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 10 |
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
| `user_profile_fetch` | 1.00 | 1.00 | +0.00 | Tied |
| `data_transform` | 0.20 | 1.00 | -0.80 | **MCP** |
| **Mean** | **0.73** | **1.00** | **-0.27** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 10 | 0 | 10 | — | 1.00 |
| `product_order_json` | MCP | 10 | 0 | 10 | — | 1.00 |
| `user_profile_fetch` | ACP | 10 | 0 | 10 | — | 1.00 |
| `user_profile_fetch` | MCP | 10 | 0 | 10 | — | 1.00 |
| `data_transform` | ACP | 10 | 0 | 10 | — | 0.20 |
| `data_transform` | MCP | 10 | 0 | 10 | — | 1.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 1.00 | 11.4 | 0.6 | 0.6 | 1673 | 14.6 |
| `product_order_json` | MCP | 1.00 | 2.0 | 0.0 | — | 341 | 1.4 |
| `user_profile_fetch` | ACP | 1.00 | 9.0 | 0.0 | 0.0 | 769 | 9.3 |
| `user_profile_fetch` | MCP | 1.00 | 2.0 | 0.0 | — | 296 | 0.8 |
| `data_transform` | ACP | 0.20 | 26.6 | 5.2 | 5.2 | 10369 | 465.7 |
| `data_transform` | MCP | 1.00 | 3.0 | 1.0 | — | 1238 | 4.5 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 1673 | 341 | 0.2× |
| `user_profile_fetch` | 769 | 296 | 0.4× |
| `data_transform` | 10369 | 1238 | 0.1× |
| **Mean** | **4270** | **625** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 886 | 10.3 |
| 2 | PASS | — | 9 | 0 | 881 | 10.5 |
| 3 | PASS | — | 13 | 1 | 2175 | 16.1 |
| 4 | PASS | — | 13 | 1 | 2159 | 16.4 |
| 5 | PASS | — | 13 | 1 | 2145 | 16.3 |
| 6 | PASS | — | 13 | 1 | 2270 | 18.2 |
| 7 | PASS | — | 9 | 0 | 897 | 11.7 |
| 8 | PASS | — | 13 | 1 | 2201 | 18.2 |
| 9 | PASS | — | 13 | 1 | 2213 | 18.7 |
| 10 | PASS | — | 9 | 0 | 899 | 9.5 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 341 | 0.8 |
| 2 | PASS | — | 2 | 0 | 341 | 0.9 |
| 3 | PASS | — | 2 | 0 | 341 | 0.9 |
| 4 | PASS | — | 2 | 0 | 341 | 1.3 |
| 5 | PASS | — | 2 | 0 | 342 | 0.8 |
| 6 | PASS | — | 2 | 0 | 341 | 2.4 |
| 7 | PASS | — | 2 | 0 | 342 | 0.8 |
| 8 | PASS | — | 2 | 0 | 341 | 4.4 |
| 9 | PASS | — | 2 | 0 | 342 | 0.9 |
| 10 | PASS | — | 2 | 0 | 341 | 0.9 |

### user_profile_fetch / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 775 | 11.1 |
| 2 | PASS | — | 9 | 0 | 766 | 9.0 |
| 3 | PASS | — | 9 | 0 | 780 | 9.9 |
| 4 | PASS | — | 9 | 0 | 761 | 9.2 |
| 5 | PASS | — | 9 | 0 | 769 | 8.8 |
| 6 | PASS | — | 9 | 0 | 764 | 8.4 |
| 7 | PASS | — | 9 | 0 | 774 | 9.0 |
| 8 | PASS | — | 9 | 0 | 766 | 7.9 |
| 9 | PASS | — | 9 | 0 | 766 | 10.3 |
| 10 | PASS | — | 9 | 0 | 771 | 9.8 |

### user_profile_fetch / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 296 | 0.7 |
| 2 | PASS | — | 2 | 0 | 296 | 0.8 |
| 3 | PASS | — | 2 | 0 | 296 | 0.9 |
| 4 | PASS | — | 2 | 0 | 296 | 0.8 |
| 5 | PASS | — | 2 | 0 | 296 | 0.8 |
| 6 | PASS | — | 2 | 0 | 296 | 0.8 |
| 7 | PASS | — | 2 | 0 | 296 | 0.9 |
| 8 | PASS | — | 2 | 0 | 296 | 0.8 |
| 9 | PASS | — | 2 | 0 | 296 | 1.0 |
| 10 | PASS | — | 2 | 0 | 296 | 0.9 |

### data_transform / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 29 | 6 | 12862 | 57.8 |
| 2 | FAIL | — | 29 | 6 | 11085 | 40.9 |
| 3 | FAIL | — | 29 | 6 | 11593 | 43.6 |
| 4 | FAIL | — | 29 | 6 | 11142 | 46.4 |
| 5 | FAIL | — | 29 | 6 | 10946 | 1223.6 |
| 6 | FAIL | — | 29 | 6 | 10938 | 42.5 |
| 7 | PASS | — | 13 | 1 | 3532 | 21.7 |
| 8 | PASS | — | 21 | 3 | 8500 | 42.9 |
| 9 | FAIL | — | 29 | 6 | 12117 | 52.1 |
| 10 | FAIL | — | 29 | 6 | 10976 | 3085.3 |

### data_transform / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 3 | 1 | 1239 | 3.6 |
| 2 | PASS | — | 3 | 1 | 1217 | 4.2 |
| 3 | PASS | — | 3 | 1 | 1234 | 8.7 |
| 4 | PASS | — | 3 | 1 | 1242 | 4.4 |
| 5 | PASS | — | 3 | 1 | 1333 | 4.3 |
| 6 | PASS | — | 3 | 1 | 1229 | 3.3 |
| 7 | PASS | — | 3 | 1 | 1209 | 3.6 |
| 8 | PASS | — | 3 | 1 | 1223 | 4.5 |
| 9 | PASS | — | 3 | 1 | 1234 | 4.6 |
| 10 | PASS | — | 3 | 1 | 1219 | 3.6 |

## Failures

**data_transform / ACP**
- trial 1: ABORTED [no noise]
- trial 2: ABORTED [no noise]
- trial 3: ABORTED [no noise]
- trial 4: ABORTED [no noise]
- trial 5: ABORTED [no noise]
- trial 6: ABORTED [no noise]
- trial 9: ABORTED [no noise]
- trial 10: ABORTED [no noise]

