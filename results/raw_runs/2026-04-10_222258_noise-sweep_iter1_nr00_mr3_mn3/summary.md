# Benchmark Run: 2026-04-10_222258_noise-sweep_iter1_nr00_mr3_mn3

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-10_222258_noise-sweep_iter1_nr00_mr3_mn3` |
| Date / Time | 2026-04-10 22:22:58 |
| Label | noise-sweep_iter1_nr00_mr3_mn3 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 3 |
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
| `product_order_json` | 1.00 | 1.00 | +0.00 | Tied |
| `user_profile_fetch` | 1.00 | 1.00 | +0.00 | Tied |
| `data_transform` | 0.67 | 1.00 | -0.33 | **MCP** |
| **Mean** | **0.89** | **1.00** | **-0.11** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 3 | 0 | 3 | — | 1.00 |
| `product_order_json` | MCP | 3 | 0 | 3 | — | 1.00 |
| `user_profile_fetch` | ACP | 3 | 0 | 3 | — | 1.00 |
| `user_profile_fetch` | MCP | 3 | 0 | 3 | — | 1.00 |
| `data_transform` | ACP | 3 | 0 | 3 | — | 0.67 |
| `data_transform` | MCP | 3 | 0 | 3 | — | 1.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 1.00 | 9.0 | 0.0 | 0.0 | 891 | 10.3 |
| `product_order_json` | MCP | 1.00 | 2.0 | 0.0 | — | 341 | 1.1 |
| `user_profile_fetch` | ACP | 1.00 | 9.0 | 0.0 | 0.0 | 764 | 8.7 |
| `user_profile_fetch` | MCP | 1.00 | 2.0 | 0.0 | — | 296 | 0.9 |
| `data_transform` | ACP | 0.67 | 18.3 | 2.7 | 2.7 | 5681 | 28.4 |
| `data_transform` | MCP | 1.00 | 3.0 | 1.0 | — | 1242 | 6.3 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 891 | 341 | 0.4× |
| `user_profile_fetch` | 764 | 296 | 0.4× |
| `data_transform` | 5681 | 1242 | 0.2× |
| **Mean** | **2445** | **626** | **0.3×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 883 | 10.6 |
| 2 | PASS | — | 9 | 0 | 893 | 10.0 |
| 3 | PASS | — | 9 | 0 | 898 | 10.3 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 341 | 1.5 |
| 2 | PASS | — | 2 | 0 | 341 | 0.8 |
| 3 | PASS | — | 2 | 0 | 341 | 0.9 |

### user_profile_fetch / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 766 | 9.0 |
| 2 | PASS | — | 9 | 0 | 761 | 8.8 |
| 3 | PASS | — | 9 | 0 | 766 | 8.2 |

### user_profile_fetch / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 296 | 0.9 |
| 2 | PASS | — | 2 | 0 | 296 | 0.9 |
| 3 | PASS | — | 2 | 0 | 296 | 0.9 |

### data_transform / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 21 | 4 | 6768 | 26.5 |
| 2 | PASS | — | 13 | 1 | 3344 | 19.2 |
| 3 | PASS | — | 21 | 3 | 6930 | 39.4 |

### data_transform / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 3 | 1 | 1229 | 5.6 |
| 2 | PASS | — | 3 | 1 | 1265 | 5.7 |
| 3 | PASS | — | 3 | 1 | 1233 | 7.8 |

## Failures

**data_transform / ACP**
- trial 1: ABORTED [no noise]

