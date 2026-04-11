# Benchmark Run: 2026-04-10_215159_v1_iter1_nr01_mr3_mn3

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-10_215159_v1_iter1_nr01_mr3_mn3` |
| Date / Time | 2026-04-10 21:51:59 |
| Label | v1_iter1_nr01_mr3_mn3 |
| Backend | lm_studio |
| Model | backend default |
| Trials per (scenario × protocol) | 3 |
| Noise rate (ε) | 0.1 |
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
| `product_order_json` | MCP | 3 | 2 | 1 | 0.00 | 0.00 |
| `user_profile_fetch` | ACP | 3 | 2 | 1 | 1.00 | 1.00 |
| `user_profile_fetch` | MCP | 3 | 2 | 1 | 0.00 | 0.00 |
| `data_transform` | ACP | 3 | 1 | 2 | 1.00 | 1.00 |
| `data_transform` | MCP | 3 | 2 | 1 | 0.00 | 0.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 1.00 | 9.0 | 0.0 | 0.0 | 683 | 93.1 |
| `product_order_json` | MCP | 0.00 | 6.0 | 3.0 | — | 4815 | 135.2 |
| `user_profile_fetch` | ACP | 1.00 | 14.3 | 1.3 | 1.3 | 1614 | 65.3 |
| `user_profile_fetch` | MCP | 0.00 | 6.0 | 3.0 | — | 3693 | 94.4 |
| `data_transform` | ACP | 1.00 | 11.7 | 0.7 | 0.7 | 1535 | 71.0 |
| `data_transform` | MCP | 0.00 | 6.0 | 3.0 | — | 6488 | 189.3 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 683 | 4815 | 7.1× |
| `user_profile_fetch` | 1614 | 3693 | 2.3× |
| `data_transform` | 1535 | 6488 | 4.2× |
| **Mean** | **1277** | **4999** | **3.9×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 731 | 129.4 |
| 2 | PASS | ×1 | 9 | 0 | 660 | 107.9 |
| 3 | PASS | — | 9 | 0 | 657 | 41.9 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | ×1 | 6 | 3 | 5197 | 151.9 |
| 2 | FAIL | ×2 | 6 | 3 | 4917 | 141.0 |
| 3 | FAIL | — | 6 | 3 | 4330 | 112.8 |

### user_profile_fetch / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 2962 | 111.8 |
| 2 | PASS | ×1 | 13 | 1 | 1269 | 51.9 |
| 3 | PASS | — | 9 | 0 | 612 | 32.2 |

### user_profile_fetch / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | ×1 | 6 | 3 | 3699 | 94.2 |
| 2 | FAIL | ×2 | 6 | 3 | 3477 | 85.0 |
| 3 | FAIL | — | 6 | 3 | 3904 | 103.8 |

### data_transform / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 879 | 54.1 |
| 2 | PASS | ×1 | 9 | 0 | 676 | 57.9 |
| 3 | PASS | — | 17 | 2 | 3049 | 101.1 |

### data_transform / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | ×1 | 6 | 3 | 6389 | 189.7 |
| 2 | FAIL | ×2 | 6 | 3 | 6522 | 183.9 |
| 3 | FAIL | — | 6 | 3 | 6552 | 194.3 |

## Failures

**product_order_json / MCP**
- trial 1: FAILED [noise×1]
- trial 2: FAILED [noise×2]
- trial 3: FAILED [no noise]

**user_profile_fetch / MCP**
- trial 1: FAILED [noise×1]
- trial 2: FAILED [noise×2]
- trial 3: FAILED [no noise]

**data_transform / MCP**
- trial 1: FAILED [noise×1]
- trial 2: FAILED [noise×2]
- trial 3: FAILED [no noise]

