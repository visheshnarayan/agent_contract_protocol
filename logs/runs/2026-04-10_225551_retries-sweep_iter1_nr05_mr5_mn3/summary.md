# Benchmark Run: 2026-04-10_225551_retries-sweep_iter1_nr05_mr5_mn3

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-10_225551_retries-sweep_iter1_nr05_mr5_mn3` |
| Date / Time | 2026-04-10 22:55:51 |
| Label | retries-sweep_iter1_nr05_mr5_mn3 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 3 |
| Noise rate (ε) | 0.5 |
| Noise seed base | 42 (seed = base + trial_index) |
| ACP max retries | 5 |
| ACP max negotiation rounds | 3 |
| MCP max retries | 5 |
| MCP helper agent | True |
| Scenarios | `product_order_json`, `user_profile_fetch`, `data_transform` |

## Task Completion Rate (TCR) — Overall

| Scenario | ACP TCR | MCP TCR | Δ (ACP − MCP) | Winner |
|---|---|---|---|---|
| `product_order_json` | 0.67 | 1.00 | -0.33 | **MCP** |
| `user_profile_fetch` | 0.67 | 0.67 | +0.00 | Tied |
| `data_transform` | 0.33 | 1.00 | -0.67 | **MCP** |
| **Mean** | **0.56** | **0.89** | **-0.33** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 3 | 2 | 1 | 1.00 | 0.00 |
| `product_order_json` | MCP | 3 | 2 | 1 | 1.00 | 1.00 |
| `user_profile_fetch` | ACP | 3 | 2 | 1 | 0.50 | 1.00 |
| `user_profile_fetch` | MCP | 3 | 1 | 2 | 1.00 | 1.00 |
| `data_transform` | ACP | 3 | 2 | 1 | 0.50 | 0.00 |
| `data_transform` | MCP | 3 | 3 | 0 | 1.00 | — |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 0.67 | 11.3 | 0.7 | 0.7 | 1636 | 19.3 |
| `product_order_json` | MCP | 1.00 | 2.7 | 0.7 | — | 582 | 3.2 |
| `user_profile_fetch` | ACP | 0.67 | 8.7 | 0.0 | 0.0 | 770 | 13.4 |
| `user_profile_fetch` | MCP | 0.67 | 2.0 | 0.0 | — | 296 | 2.7 |
| `data_transform` | ACP | 0.33 | 14.7 | 2.3 | 2.3 | 4715 | 30.4 |
| `data_transform` | MCP | 1.00 | 3.3 | 1.3 | — | 1449 | 5.6 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 1636 | 582 | 0.4× |
| `user_profile_fetch` | 770 | 296 | 0.4× |
| `data_transform` | 4715 | 1449 | 0.3× |
| **Mean** | **2374** | **776** | **0.3×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 8 | 0 | 888 | 14.3 |
| 2 | PASS | ×2 | 17 | 2 | 3126 | 27.2 |
| 3 | PASS | ×1 | 9 | 0 | 895 | 16.5 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 341 | 2.0 |
| 2 | PASS | ×2 | 4 | 2 | 1064 | 4.7 |
| 3 | PASS | ×1 | 2 | 0 | 341 | 2.9 |

### user_profile_fetch / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 761 | 11.3 |
| 2 | FAIL | ×1 | 8 | 0 | 773 | 15.5 |
| 3 | PASS | ×1 | 9 | 0 | 776 | 13.5 |

### user_profile_fetch / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 296 | 0.8 |
| 3 | PASS | ×1 | 2 | 0 | 296 | 4.5 |

### data_transform / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | ×2 | 22 | 4 | 7441 | 53.7 |
| 2 | PASS | ×2 | 21 | 3 | 6705 | 35.0 |
| 3 | FAIL | — | 1 | 0 | 0 | 2.5 |

### data_transform / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 3 | 1 | 1240 | 4.7 |
| 2 | PASS | ×2 | 4 | 2 | 1886 | 7.1 |
| 3 | PASS | ×1 | 3 | 1 | 1222 | 4.9 |

## Failures

**product_order_json / ACP**
- trial 1: ABORTED [no noise]

**user_profile_fetch / ACP**
- trial 2: ABORTED [noise×1]

**user_profile_fetch / MCP**
- trial 2: exception — Error code: 429 - {'type': 'error', 'error': {'type': 'rate_limit_error', 'message': "This request would exceed your organization's rate limit of 50 requests per minute (org: 648be7da-f178-46ea-8e5b-772414cf23c0, model: claude-haiku-4-5-20251001). For details, refer to: https://docs.claude.com/en/api/rate-limits. You can see the response headers for current usage. Please reduce the prompt length or the maximum tokens requested, or try again later. You may also contact sales at https://claude.com/contact-sales to discuss your options for a rate limit increase."}, 'request_id': 'req_011CZwEVmmbWHZthsfTuh1An'}

**data_transform / ACP**
- trial 1: ABORTED [noise×2]
- trial 3: ABORTED [no noise]

