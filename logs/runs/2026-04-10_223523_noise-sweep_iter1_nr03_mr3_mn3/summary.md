# Benchmark Run: 2026-04-10_223523_noise-sweep_iter1_nr03_mr3_mn3

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-10_223523_noise-sweep_iter1_nr03_mr3_mn3` |
| Date / Time | 2026-04-10 22:35:23 |
| Label | noise-sweep_iter1_nr03_mr3_mn3 |
| Backend | anthropic |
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
| `product_order_json` | 0.67 | 1.00 | -0.33 | **MCP** |
| `user_profile_fetch` | 0.67 | 1.00 | -0.33 | **MCP** |
| `data_transform` | 0.00 | 0.67 | -0.67 | **MCP** |
| **Mean** | **0.44** | **0.89** | **-0.44** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 3 | 1 | 2 | 1.00 | 0.50 |
| `product_order_json` | MCP | 3 | 1 | 2 | 1.00 | 1.00 |
| `user_profile_fetch` | ACP | 3 | 0 | 3 | — | 0.67 |
| `user_profile_fetch` | MCP | 3 | 1 | 2 | 1.00 | 1.00 |
| `data_transform` | ACP | 3 | 2 | 1 | 0.00 | 0.00 |
| `data_transform` | MCP | 3 | 2 | 1 | 1.00 | — |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 0.67 | 10.0 | 0.7 | 0.7 | 1385 | 15.8 |
| `product_order_json` | MCP | 1.00 | 2.3 | 0.3 | — | 466 | 2.5 |
| `user_profile_fetch` | ACP | 0.67 | 7.3 | 0.0 | 0.0 | 516 | 9.7 |
| `user_profile_fetch` | MCP | 1.00 | 2.3 | 0.3 | — | 418 | 2.7 |
| `data_transform` | ACP | 0.00 | 15.3 | 2.7 | 2.7 | 4823 | 37.3 |
| `data_transform` | MCP | 0.67 | 3.0 | 1.0 | — | 1226 | 5.2 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 1385 | 466 | 0.3× |
| `user_profile_fetch` | 516 | 418 | 0.8× |
| `data_transform` | 4823 | 1226 | 0.3× |
| **Mean** | **2241** | **703** | **0.3×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 873 | 12.9 |
| 2 | PASS | ×1 | 17 | 2 | 3281 | 24.5 |
| 3 | FAIL | — | 4 | 0 | 1 | 9.9 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 341 | 3.1 |
| 2 | PASS | ×1 | 3 | 1 | 717 | 3.6 |
| 3 | PASS | — | 2 | 0 | 341 | 0.8 |

### user_profile_fetch / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 775 | 11.3 |
| 2 | FAIL | — | 4 | 0 | 1 | 8.7 |
| 3 | PASS | — | 9 | 0 | 771 | 9.1 |

### user_profile_fetch / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 296 | 2.8 |
| 2 | PASS | ×1 | 3 | 1 | 663 | 4.4 |
| 3 | PASS | — | 2 | 0 | 296 | 0.9 |

### data_transform / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | ×2 | 21 | 4 | 7644 | 54.5 |
| 2 | FAIL | ×2 | 21 | 4 | 6823 | 40.2 |
| 3 | FAIL | — | 4 | 0 | 1 | 17.1 |

### data_transform / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 3 | 1 | 1235 | 4.5 |
| 2 | PASS | ×1 | 3 | 1 | 1216 | 5.9 |

## Failures

**product_order_json / ACP**
- trial 3: ABORTED [no noise]

**user_profile_fetch / ACP**
- trial 2: ABORTED [no noise]

**data_transform / ACP**
- trial 1: ABORTED [noise×2]
- trial 2: ABORTED [noise×2]
- trial 3: ABORTED [no noise]

**data_transform / MCP**
- trial 3: exception — Error code: 429 - {'type': 'error', 'error': {'type': 'rate_limit_error', 'message': "This request would exceed your organization's rate limit of 50 requests per minute (org: 648be7da-f178-46ea-8e5b-772414cf23c0, model: claude-haiku-4-5-20251001). For details, refer to: https://docs.claude.com/en/api/rate-limits. You can see the response headers for current usage. Please reduce the prompt length or the maximum tokens requested, or try again later. You may also contact sales at https://claude.com/contact-sales to discuss your options for a rate limit increase."}, 'request_id': 'req_011CZwD54gmTteyEkzNRfqB9'}

