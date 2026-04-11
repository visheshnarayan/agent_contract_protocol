# Benchmark Run: 2026-04-10_225314_v1_iter1_nr03_mr3_mn3

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-10_225314_v1_iter1_nr03_mr3_mn3` |
| Date / Time | 2026-04-10 22:53:14 |
| Label | v1_iter1_nr03_mr3_mn3 |
| Backend | lm_studio |
| Model | backend default |
| Trials per (scenario × protocol) | 3 |
| Noise rate (ε) | 0.3 |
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
| `user_profile_fetch` | 0.67 | 0.67 | +0.00 | Tied |
| `data_transform` | 1.00 | 0.00 | +1.00 | **ACP** |
| **Mean** | **0.89** | **0.22** | **+0.67** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 3 | 1 | 2 | 1.00 | 1.00 |
| `product_order_json` | MCP | 3 | 3 | 0 | 0.00 | — |
| `user_profile_fetch` | ACP | 3 | 2 | 1 | 0.50 | 1.00 |
| `user_profile_fetch` | MCP | 3 | 3 | 0 | 0.67 | — |
| `data_transform` | ACP | 3 | 1 | 2 | 1.00 | 1.00 |
| `data_transform` | MCP | 3 | 3 | 0 | 0.00 | — |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 1.00 | 9.0 | 0.0 | 0.0 | 632 | 35.7 |
| `product_order_json` | MCP | 0.00 | 6.3 | 3.0 | — | 4744 | 124.8 |
| `user_profile_fetch` | ACP | 0.67 | 13.0 | 1.3 | 1.3 | 1329 | 55.0 |
| `user_profile_fetch` | MCP | 0.67 | 5.0 | 2.7 | — | 3032 | 80.6 |
| `data_transform` | ACP | 1.00 | 9.0 | 0.0 | 0.0 | 950 | 54.7 |
| `data_transform` | MCP | 0.00 | 6.0 | 3.0 | — | 6534 | 386.2 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 632 | 4744 | 7.5× |
| `user_profile_fetch` | 1329 | 3032 | 2.3× |
| `data_transform` | 950 | 6534 | 6.9× |
| **Mean** | **970** | **4770** | **4.9×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 621 | 35.1 |
| 2 | PASS | ×1 | 9 | 0 | 656 | 36.1 |
| 3 | PASS | — | 9 | 0 | 618 | 35.8 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | ×2 | 6 | 3 | 4557 | 115.9 |
| 2 | FAIL | ×2 | 7 | 3 | 4746 | 128.6 |
| 3 | FAIL | ×1 | 6 | 3 | 4929 | 130.0 |

### user_profile_fetch / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | ×3 | 21 | 4 | 2783 | 101.3 |
| 2 | PASS | ×1 | 9 | 0 | 609 | 33.6 |
| 3 | PASS | — | 9 | 0 | 596 | 30.1 |

### user_profile_fetch / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×3 | 5 | 3 | 2741 | 69.6 |
| 2 | PASS | ×1 | 4 | 2 | 1876 | 45.4 |
| 3 | FAIL | ×1 | 6 | 3 | 4480 | 126.7 |

### data_transform / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 1024 | 60.4 |
| 2 | PASS | ×1 | 9 | 0 | 959 | 55.2 |
| 3 | PASS | — | 9 | 0 | 868 | 48.5 |

### data_transform / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | ×2 | 6 | 3 | 6239 | 182.5 |
| 2 | FAIL | ×2 | 6 | 3 | 6747 | 786.2 |
| 3 | FAIL | ×1 | 6 | 3 | 6616 | 189.9 |

## Failures

**product_order_json / MCP**
- trial 1: FAILED [noise×2]
- trial 2: FAILED [noise×2]
- trial 3: FAILED [noise×1]

**user_profile_fetch / ACP**
- trial 1: ABORTED [noise×3]

**user_profile_fetch / MCP**
- trial 3: FAILED [noise×1]

**data_transform / MCP**
- trial 1: FAILED [noise×2]
- trial 2: FAILED [noise×2]
- trial 3: FAILED [noise×1]

