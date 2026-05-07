# Benchmark Run: 2026-04-10_212433_v1_iter1_nr00_mr3_mn3

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-10_212433_v1_iter1_nr00_mr3_mn3` |
| Date / Time | 2026-04-10 21:24:33 |
| Label | v1_iter1_nr00_mr3_mn3 |
| Backend | lm_studio |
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
| `product_order_json` | 1.00 | 0.00 | +1.00 | **ACP** |
| `user_profile_fetch` | 1.00 | 0.00 | +1.00 | **ACP** |
| `data_transform` | 1.00 | 0.00 | +1.00 | **ACP** |
| **Mean** | **1.00** | **0.00** | **+1.00** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 3 | 0 | 3 | — | 1.00 |
| `product_order_json` | MCP | 3 | 0 | 3 | — | 0.00 |
| `user_profile_fetch` | ACP | 3 | 0 | 3 | — | 1.00 |
| `user_profile_fetch` | MCP | 3 | 0 | 3 | — | 0.00 |
| `data_transform` | ACP | 3 | 0 | 3 | — | 1.00 |
| `data_transform` | MCP | 3 | 0 | 3 | — | 0.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 1.00 | 9.0 | 0.0 | 0.0 | 667 | 37.1 |
| `product_order_json` | MCP | 0.00 | 6.0 | 3.0 | — | 4977 | 135.3 |
| `user_profile_fetch` | ACP | 1.00 | 10.3 | 0.3 | 0.3 | 857 | 39.9 |
| `user_profile_fetch` | MCP | 0.00 | 6.0 | 3.0 | — | 3786 | 94.2 |
| `data_transform` | ACP | 1.00 | 9.0 | 0.0 | 0.0 | 914 | 52.6 |
| `data_transform` | MCP | 0.00 | 6.0 | 3.0 | — | 6325 | 189.4 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 667 | 4977 | 7.5× |
| `user_profile_fetch` | 857 | 3786 | 4.4× |
| `data_transform` | 914 | 6325 | 6.9× |
| **Mean** | **813** | **5029** | **6.2×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 694 | 39.4 |
| 2 | PASS | — | 9 | 0 | 693 | 40.1 |
| 3 | PASS | — | 9 | 0 | 615 | 31.7 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 6 | 3 | 4914 | 130.8 |
| 2 | FAIL | — | 6 | 3 | 4809 | 130.5 |
| 3 | FAIL | — | 6 | 3 | 5207 | 144.5 |

### user_profile_fetch / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 594 | 32.4 |
| 2 | PASS | — | 9 | 0 | 634 | 31.4 |
| 3 | PASS | — | 13 | 1 | 1342 | 55.8 |

### user_profile_fetch / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 6 | 3 | 3823 | 93.5 |
| 2 | FAIL | — | 6 | 3 | 4120 | 107.8 |
| 3 | FAIL | — | 6 | 3 | 3414 | 81.5 |

### data_transform / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 997 | 59.5 |
| 2 | PASS | — | 9 | 0 | 875 | 49.6 |
| 3 | PASS | — | 9 | 0 | 870 | 48.6 |

### data_transform / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 6 | 3 | 6417 | 184.7 |
| 2 | FAIL | — | 6 | 3 | 6271 | 179.1 |
| 3 | FAIL | — | 6 | 3 | 6286 | 204.3 |

## Failures

**product_order_json / MCP**
- trial 1: FAILED [no noise]
- trial 2: FAILED [no noise]
- trial 3: FAILED [no noise]

**user_profile_fetch / MCP**
- trial 1: FAILED [no noise]
- trial 2: FAILED [no noise]
- trial 3: FAILED [no noise]

**data_transform / MCP**
- trial 1: FAILED [no noise]
- trial 2: FAILED [no noise]
- trial 3: FAILED [no noise]

