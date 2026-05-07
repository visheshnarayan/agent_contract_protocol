# Benchmark Run: 2026-04-10_223800_retries-sweep_iter1_nr02_mr3_mn3

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-10_223800_retries-sweep_iter1_nr02_mr3_mn3` |
| Date / Time | 2026-04-10 22:38:00 |
| Label | retries-sweep_iter1_nr02_mr3_mn3 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 3 |
| Noise rate (ε) | 0.2 |
| Noise seed base | 42 (seed = base + trial_index) |
| ACP max retries | 3 |
| ACP max negotiation rounds | 3 |
| MCP max retries | 3 |
| MCP helper agent | True |
| Scenarios | `product_order_json`, `user_profile_fetch`, `data_transform` |

## Task Completion Rate (TCR) — Overall

| Scenario | ACP TCR | MCP TCR | Δ (ACP − MCP) | Winner |
|---|---|---|---|---|
| `product_order_json` | 0.67 | 1.00 | -0.33 | **MCP** |
| `user_profile_fetch` | 0.33 | 0.67 | -0.33 | **MCP** |
| `data_transform` | 0.00 | 1.00 | -1.00 | **MCP** |
| **Mean** | **0.33** | **0.89** | **-0.56** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 3 | 2 | 1 | 1.00 | 0.00 |
| `product_order_json` | MCP | 3 | 1 | 2 | 1.00 | 1.00 |
| `user_profile_fetch` | ACP | 3 | 1 | 2 | 1.00 | 0.00 |
| `user_profile_fetch` | MCP | 3 | 1 | 2 | 1.00 | 1.00 |
| `data_transform` | ACP | 3 | 3 | 0 | 0.00 | — |
| `data_transform` | MCP | 3 | 2 | 1 | 1.00 | 1.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 0.67 | 9.7 | 0.7 | 0.7 | 1391 | 19.1 |
| `product_order_json` | MCP | 1.00 | 2.3 | 0.3 | — | 467 | 2.2 |
| `user_profile_fetch` | ACP | 0.33 | 6.0 | 0.3 | 0.3 | 582 | 8.2 |
| `user_profile_fetch` | MCP | 0.67 | 2.5 | 0.5 | — | 478 | 2.0 |
| `data_transform` | ACP | 0.00 | 21.0 | 4.0 | 4.0 | 7654 | 48.6 |
| `data_transform` | MCP | 1.00 | 3.0 | 1.0 | — | 1227 | 4.7 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 1391 | 467 | 0.3× |
| `user_profile_fetch` | 582 | 478 | 0.8× |
| `data_transform` | 7654 | 1227 | 0.2× |
| **Mean** | **3209** | **724** | **0.2×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 13 | 1 | 2206 | 30.5 |
| 2 | PASS | ×1 | 13 | 1 | 1967 | 21.2 |
| 3 | FAIL | — | 3 | 0 | 0 | 5.5 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 342 | 2.0 |
| 2 | PASS | ×1 | 3 | 1 | 717 | 1.7 |
| 3 | PASS | — | 2 | 0 | 341 | 3.0 |

### user_profile_fetch / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 4 | 0 | 1 | 6.6 |
| 2 | PASS | ×1 | 13 | 1 | 1746 | 15.5 |
| 3 | FAIL | — | 1 | 0 | 0 | 2.3 |

### user_profile_fetch / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 2 | PASS | ×1 | 3 | 1 | 660 | 3.1 |
| 3 | PASS | — | 2 | 0 | 296 | 0.8 |

### data_transform / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | ×1 | 21 | 4 | 7950 | 43.9 |
| 2 | FAIL | ×2 | 21 | 4 | 7414 | 51.8 |
| 3 | FAIL | ×1 | 21 | 4 | 7597 | 50.1 |

### data_transform / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 3 | 1 | 1223 | 4.5 |
| 2 | PASS | ×1 | 3 | 1 | 1240 | 5.8 |
| 3 | PASS | — | 3 | 1 | 1219 | 3.8 |

## Failures

**product_order_json / ACP**
- trial 3: ABORTED [no noise]

**user_profile_fetch / ACP**
- trial 1: ABORTED [no noise]
- trial 3: ABORTED [no noise]

**user_profile_fetch / MCP**
- trial 1: exception — Error code: 429 - {'type': 'error', 'error': {'type': 'rate_limit_error', 'message': "This request would exceed your organization's rate limit of 50 requests per minute (org: 648be7da-f178-46ea-8e5b-772414cf23c0, model: claude-haiku-4-5-20251001). For details, refer to: https://docs.claude.com/en/api/rate-limits. You can see the response headers for current usage. Please reduce the prompt length or the maximum tokens requested, or try again later. You may also contact sales at https://claude.com/contact-sales to discuss your options for a rate limit increase."}, 'request_id': 'req_011CZwD7GMnxkAfVqCmqbWS6'}

**data_transform / ACP**
- trial 1: ABORTED [noise×1]
- trial 2: ABORTED [noise×2]
- trial 3: ABORTED [noise×1]

