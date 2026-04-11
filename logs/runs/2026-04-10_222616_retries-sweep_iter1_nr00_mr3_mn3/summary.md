# Benchmark Run: 2026-04-10_222616_retries-sweep_iter1_nr00_mr3_mn3

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-10_222616_retries-sweep_iter1_nr00_mr3_mn3` |
| Date / Time | 2026-04-10 22:26:16 |
| Label | retries-sweep_iter1_nr00_mr3_mn3 |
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
| `user_profile_fetch` | 0.67 | 0.67 | +0.00 | Tied |
| `data_transform` | 0.00 | 1.00 | -1.00 | **MCP** |
| **Mean** | **0.56** | **0.89** | **-0.33** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 3 | 0 | 3 | — | 1.00 |
| `product_order_json` | MCP | 3 | 0 | 3 | — | 1.00 |
| `user_profile_fetch` | ACP | 3 | 0 | 3 | — | 0.67 |
| `user_profile_fetch` | MCP | 3 | 0 | 3 | — | 1.00 |
| `data_transform` | ACP | 3 | 0 | 3 | — | 0.00 |
| `data_transform` | MCP | 3 | 0 | 3 | — | 1.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 1.00 | 10.3 | 0.3 | 0.3 | 1366 | 21.8 |
| `product_order_json` | MCP | 1.00 | 2.0 | 0.0 | — | 341 | 1.6 |
| `user_profile_fetch` | ACP | 0.67 | 7.0 | 0.0 | 0.0 | 514 | 10.5 |
| `user_profile_fetch` | MCP | 0.67 | 2.0 | 0.0 | — | 296 | 2.0 |
| `data_transform` | ACP | 0.00 | 19.3 | 3.3 | 3.3 | 6891 | 48.9 |
| `data_transform` | MCP | 1.00 | 3.0 | 1.0 | — | 1258 | 6.6 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 1366 | 341 | 0.2× |
| `user_profile_fetch` | 514 | 296 | 0.6× |
| `data_transform` | 6891 | 1258 | 0.2× |
| **Mean** | **2924** | **632** | **0.2×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 892 | 15.7 |
| 2 | PASS | — | 13 | 1 | 2330 | 32.9 |
| 3 | PASS | — | 9 | 0 | 877 | 16.8 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 341 | 3.4 |
| 2 | PASS | — | 2 | 0 | 341 | 0.7 |
| 3 | PASS | — | 2 | 0 | 342 | 0.8 |

### user_profile_fetch / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 771 | 12.0 |
| 2 | PASS | — | 9 | 0 | 770 | 14.7 |
| 3 | FAIL | — | 3 | 0 | 0 | 4.8 |

### user_profile_fetch / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 296 | 3.3 |
| 2 | PASS | — | 2 | 0 | 296 | 0.7 |

### data_transform / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 16 | 2 | 5484 | 31.3 |
| 2 | FAIL | — | 21 | 4 | 7046 | 53.9 |
| 3 | FAIL | — | 21 | 4 | 8142 | 61.5 |

### data_transform / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 3 | 1 | 1297 | 8.4 |
| 2 | PASS | — | 3 | 1 | 1242 | 4.6 |
| 3 | PASS | — | 3 | 1 | 1234 | 6.8 |

## Failures

**user_profile_fetch / ACP**
- trial 3: ABORTED [no noise]

**user_profile_fetch / MCP**
- trial 3: exception — Error code: 429 - {'type': 'error', 'error': {'type': 'rate_limit_error', 'message': "This request would exceed your organization's rate limit of 50 requests per minute (org: 648be7da-f178-46ea-8e5b-772414cf23c0, model: claude-haiku-4-5-20251001). For details, refer to: https://docs.claude.com/en/api/rate-limits. You can see the response headers for current usage. Please reduce the prompt length or the maximum tokens requested, or try again later. You may also contact sales at https://claude.com/contact-sales to discuss your options for a rate limit increase."}, 'request_id': 'req_011CZwCEfY9LDZzGHgTYZWxi'}

**data_transform / ACP**
- trial 1: ABORTED [no noise]
- trial 2: ABORTED [no noise]
- trial 3: ABORTED [no noise]

