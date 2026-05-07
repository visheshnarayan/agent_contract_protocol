# Benchmark Run: 2026-04-10_224331_noise-sweep_iter2_nr00_mr1_mn3

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-10_224331_noise-sweep_iter2_nr00_mr1_mn3` |
| Date / Time | 2026-04-10 22:43:31 |
| Label | noise-sweep_iter2_nr00_mr1_mn3 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 10 |
| Noise rate (ε) | 0.0 |
| Noise seed base | 42 (seed = base + trial_index) |
| ACP max retries | 1 |
| ACP max negotiation rounds | 3 |
| MCP max retries | 1 |
| MCP helper agent | True |
| Scenarios | `product_order_json`, `user_profile_fetch`, `data_transform` |

## Task Completion Rate (TCR) — Overall

| Scenario | ACP TCR | MCP TCR | Δ (ACP − MCP) | Winner |
|---|---|---|---|---|
| `product_order_json` | 0.70 | 1.00 | -0.30 | **MCP** |
| `user_profile_fetch` | 0.80 | 0.90 | -0.10 | **MCP** |
| `data_transform` | 0.20 | 1.00 | -0.80 | **MCP** |
| **Mean** | **0.57** | **0.97** | **-0.40** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 10 | 0 | 10 | — | 0.70 |
| `product_order_json` | MCP | 10 | 0 | 10 | — | 1.00 |
| `user_profile_fetch` | ACP | 10 | 0 | 10 | — | 0.80 |
| `user_profile_fetch` | MCP | 10 | 0 | 10 | — | 1.00 |
| `data_transform` | ACP | 10 | 0 | 10 | — | 0.20 |
| `data_transform` | MCP | 10 | 0 | 10 | — | 1.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 0.70 | 12.6 | 1.2 | 1.2 | 2076 | 24.0 |
| `product_order_json` | MCP | 1.00 | 2.0 | 0.0 | — | 341 | 1.7 |
| `user_profile_fetch` | ACP | 0.80 | 8.0 | 0.0 | 0.0 | 613 | 10.8 |
| `user_profile_fetch` | MCP | 0.90 | 2.0 | 0.0 | — | 296 | 1.2 |
| `data_transform` | ACP | 0.20 | 12.2 | 1.6 | 1.6 | 3001 | 32.6 |
| `data_transform` | MCP | 1.00 | 3.0 | 1.0 | — | 1235 | 5.2 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 2076 | 341 | 0.2× |
| `user_profile_fetch` | 613 | 296 | 0.5× |
| `data_transform` | 3001 | 1235 | 0.4× |
| **Mean** | **1896** | **624** | **0.3×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 13 | 1 | 2211 | 16.1 |
| 2 | PASS | — | 13 | 1 | 2149 | 18.8 |
| 3 | PASS | — | 13 | 1 | 2105 | 19.5 |
| 4 | PASS | — | 13 | 1 | 2299 | 28.4 |
| 5 | FAIL | — | 13 | 2 | 2193 | 27.8 |
| 6 | PASS | — | 13 | 1 | 2228 | 25.6 |
| 7 | PASS | — | 9 | 0 | 907 | 18.1 |
| 8 | FAIL | — | 13 | 2 | 2293 | 28.1 |
| 9 | PASS | — | 13 | 1 | 2247 | 28.8 |
| 10 | FAIL | — | 13 | 2 | 2125 | 28.7 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 341 | 2.0 |
| 2 | PASS | — | 2 | 0 | 341 | 0.9 |
| 3 | PASS | — | 2 | 0 | 341 | 0.9 |
| 4 | PASS | — | 2 | 0 | 342 | 0.9 |
| 5 | PASS | — | 2 | 0 | 342 | 2.9 |
| 6 | PASS | — | 2 | 0 | 341 | 1.0 |
| 7 | PASS | — | 2 | 0 | 341 | 1.0 |
| 8 | PASS | — | 2 | 0 | 341 | 2.2 |
| 9 | PASS | — | 2 | 0 | 342 | 3.1 |
| 10 | PASS | — | 2 | 0 | 341 | 1.9 |

### user_profile_fetch / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 796 | 8.9 |
| 2 | FAIL | — | 4 | 0 | 1 | 6.5 |
| 3 | PASS | — | 9 | 0 | 770 | 15.5 |
| 4 | PASS | — | 9 | 0 | 742 | 10.6 |
| 5 | PASS | — | 9 | 0 | 741 | 11.6 |
| 6 | PASS | — | 9 | 0 | 761 | 13.0 |
| 7 | FAIL | — | 4 | 0 | 1 | 6.8 |
| 8 | PASS | — | 9 | 0 | 767 | 11.9 |
| 9 | PASS | — | 9 | 0 | 776 | 11.4 |
| 10 | PASS | — | 9 | 0 | 771 | 12.3 |

### user_profile_fetch / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 295 | 1.9 |
| 2 | PASS | — | 2 | 0 | 296 | 0.8 |
| 3 | PASS | — | 2 | 0 | 296 | 0.8 |
| 5 | PASS | — | 2 | 0 | 296 | 2.4 |
| 6 | PASS | — | 2 | 0 | 296 | 1.2 |
| 7 | PASS | — | 2 | 0 | 296 | 0.8 |
| 8 | PASS | — | 2 | 0 | 296 | 0.8 |
| 9 | PASS | — | 2 | 0 | 296 | 1.0 |
| 10 | PASS | — | 2 | 0 | 296 | 1.0 |

### data_transform / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 13 | 2 | 3229 | 28.3 |
| 2 | PASS | — | 9 | 0 | 1472 | 27.4 |
| 3 | FAIL | — | 13 | 2 | 3261 | 36.7 |
| 4 | FAIL | — | 13 | 2 | 3288 | 35.4 |
| 5 | PASS | — | 9 | 0 | 1460 | 25.6 |
| 6 | FAIL | — | 13 | 2 | 3268 | 41.6 |
| 7 | FAIL | — | 13 | 2 | 3453 | 23.4 |
| 8 | FAIL | — | 13 | 2 | 3755 | 43.4 |
| 9 | FAIL | — | 13 | 2 | 3363 | 34.3 |
| 10 | FAIL | — | 13 | 2 | 3457 | 29.7 |

### data_transform / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 3 | 1 | 1239 | 6.8 |
| 2 | PASS | — | 3 | 1 | 1236 | 4.8 |
| 3 | PASS | — | 3 | 1 | 1224 | 4.7 |
| 4 | PASS | — | 3 | 1 | 1233 | 3.6 |
| 5 | PASS | — | 3 | 1 | 1231 | 6.2 |
| 6 | PASS | — | 3 | 1 | 1238 | 5.8 |
| 7 | PASS | — | 3 | 1 | 1248 | 5.7 |
| 8 | PASS | — | 3 | 1 | 1242 | 5.1 |
| 9 | PASS | — | 3 | 1 | 1224 | 4.3 |
| 10 | PASS | — | 3 | 1 | 1234 | 4.7 |

## Failures

**product_order_json / ACP**
- trial 5: ABORTED [no noise]
- trial 8: ABORTED [no noise]
- trial 10: ABORTED [no noise]

**user_profile_fetch / ACP**
- trial 2: ABORTED [no noise]
- trial 7: ABORTED [no noise]

**user_profile_fetch / MCP**
- trial 4: exception — Error code: 429 - {'type': 'error', 'error': {'type': 'rate_limit_error', 'message': "This request would exceed your organization's rate limit of 50 requests per minute (org: 648be7da-f178-46ea-8e5b-772414cf23c0, model: claude-haiku-4-5-20251001). For details, refer to: https://docs.claude.com/en/api/rate-limits. You can see the response headers for current usage. Please reduce the prompt length or the maximum tokens requested, or try again later. You may also contact sales at https://claude.com/contact-sales to discuss your options for a rate limit increase."}, 'request_id': 'req_011CZwDtPEYVYegx2f5ZZ6Ub'}

**data_transform / ACP**
- trial 1: ABORTED [no noise]
- trial 3: ABORTED [no noise]
- trial 4: ABORTED [no noise]
- trial 6: ABORTED [no noise]
- trial 7: ABORTED [no noise]
- trial 8: ABORTED [no noise]
- trial 9: ABORTED [no noise]
- trial 10: ABORTED [no noise]

