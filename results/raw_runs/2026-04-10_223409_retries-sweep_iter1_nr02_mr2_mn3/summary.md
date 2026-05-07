# Benchmark Run: 2026-04-10_223409_retries-sweep_iter1_nr02_mr2_mn3

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-10_223409_retries-sweep_iter1_nr02_mr2_mn3` |
| Date / Time | 2026-04-10 22:34:09 |
| Label | retries-sweep_iter1_nr02_mr2_mn3 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 3 |
| Noise rate (ε) | 0.2 |
| Noise seed base | 42 (seed = base + trial_index) |
| ACP max retries | 2 |
| ACP max negotiation rounds | 3 |
| MCP max retries | 2 |
| MCP helper agent | True |
| Scenarios | `product_order_json`, `user_profile_fetch`, `data_transform` |

## Task Completion Rate (TCR) — Overall

| Scenario | ACP TCR | MCP TCR | Δ (ACP − MCP) | Winner |
|---|---|---|---|---|
| `product_order_json` | 1.00 | 1.00 | +0.00 | Tied |
| `user_profile_fetch` | 0.67 | 0.67 | +0.00 | Tied |
| `data_transform` | 0.00 | 1.00 | -1.00 | **MCP** |
| **Mean** | **0.56** | **0.89** | **-0.33** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 3 | 2 | 1 | 1.00 | 1.00 |
| `product_order_json` | MCP | 3 | 1 | 2 | 1.00 | 1.00 |
| `user_profile_fetch` | ACP | 3 | 1 | 2 | 1.00 | 0.50 |
| `user_profile_fetch` | MCP | 3 | 1 | 2 | 1.00 | 1.00 |
| `data_transform` | ACP | 3 | 1 | 2 | 0.00 | 0.00 |
| `data_transform` | MCP | 3 | 2 | 1 | 1.00 | 1.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 1.00 | 13.0 | 1.0 | 1.0 | 2190 | 24.7 |
| `product_order_json` | MCP | 1.00 | 2.3 | 0.3 | — | 467 | 3.1 |
| `user_profile_fetch` | ACP | 0.67 | 7.7 | 0.3 | 0.3 | 823 | 10.8 |
| `user_profile_fetch` | MCP | 0.67 | 2.5 | 0.5 | — | 480 | 1.9 |
| `data_transform` | ACP | 0.00 | 12.0 | 1.7 | 1.7 | 3719 | 29.9 |
| `data_transform` | MCP | 1.00 | 3.0 | 1.0 | — | 1274 | 6.1 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 2190 | 467 | 0.2× |
| `user_profile_fetch` | 823 | 480 | 0.6× |
| `data_transform` | 3719 | 1274 | 0.3× |
| **Mean** | **2244** | **740** | **0.3×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 13 | 1 | 2200 | 25.6 |
| 2 | PASS | ×1 | 13 | 1 | 2009 | 19.5 |
| 3 | PASS | — | 13 | 1 | 2361 | 29.1 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 341 | 3.0 |
| 2 | PASS | ×1 | 3 | 1 | 717 | 4.2 |
| 3 | PASS | — | 2 | 0 | 342 | 2.0 |

### user_profile_fetch / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 1 | 0 | 0 | 2.3 |
| 2 | PASS | ×1 | 13 | 1 | 1728 | 19.4 |
| 3 | PASS | — | 9 | 0 | 741 | 10.7 |

### user_profile_fetch / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 2 | PASS | ×1 | 3 | 1 | 664 | 3.2 |
| 3 | PASS | — | 2 | 0 | 296 | 0.7 |

### data_transform / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | ×1 | 16 | 2 | 5011 | 28.2 |
| 2 | FAIL | — | 3 | 0 | 0 | 11.1 |
| 3 | FAIL | — | 17 | 3 | 6146 | 50.5 |

### data_transform / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 3 | 1 | 1234 | 9.2 |
| 2 | PASS | ×1 | 3 | 1 | 1237 | 4.9 |
| 3 | PASS | — | 3 | 1 | 1351 | 4.4 |

## Failures

**user_profile_fetch / ACP**
- trial 1: ABORTED [no noise]

**user_profile_fetch / MCP**
- trial 1: exception — Error code: 429 - {'type': 'error', 'error': {'type': 'rate_limit_error', 'message': "This request would exceed your organization's rate limit of 50 requests per minute (org: 648be7da-f178-46ea-8e5b-772414cf23c0, model: claude-haiku-4-5-20251001). For details, refer to: https://docs.claude.com/en/api/rate-limits. You can see the response headers for current usage. Please reduce the prompt length or the maximum tokens requested, or try again later. You may also contact sales at https://claude.com/contact-sales to discuss your options for a rate limit increase."}, 'request_id': 'req_011CZwCrFNbZHuTcszPBq7Mw'}

**data_transform / ACP**
- trial 1: ABORTED [noise×1]
- trial 2: ABORTED [no noise]
- trial 3: ABORTED [no noise]

