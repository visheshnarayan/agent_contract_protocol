# Benchmark Run: 2026-04-11_164933_validate-baseline-v3

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-11_164933_validate-baseline-v3` |
| Date / Time | 2026-04-11 16:49:33 |
| Label | validate-baseline-v3 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 3 |
| Noise rate (ε) | 0.0 |
| Noise seed base | 42 (seed = base + trial_index) |
| ACP max retries | 3 |
| ACP max negotiation rounds | 3 |
| MCP max retries | 3 |
| MCP helper agent | True |
| MCP rule repair | True |
| Scenarios | `product_order_json`, `expense_claim` |

## Task Completion Rate (TCR) — Overall

| Scenario | ACP TCR | MCP TCR | Δ (ACP − MCP) | Winner |
|---|---|---|---|---|
| `product_order_json` | 1.00 | 1.00 | +0.00 | Tied |
| `expense_claim` | 1.00 | 1.00 | +0.00 | Tied |
| **Mean** | **1.00** | **1.00** | **+0.00** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 3 | 0 | 3 | — | 1.00 |
| `product_order_json` | MCP | 3 | 0 | 3 | — | 1.00 |
| `expense_claim` | ACP | 3 | 0 | 3 | — | 1.00 |
| `expense_claim` | MCP | 3 | 0 | 3 | — | 1.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 1.00 | 14.3 | 1.3 | 1.3 | 6671 | 9.3 |
| `product_order_json` | MCP | 1.00 | 1.0 | 0.0 | — | 341 | 0.9 |
| `expense_claim` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 9322 | 11.4 |
| `expense_claim` | MCP | 1.00 | 1.0 | 0.0 | — | 563 | 2.3 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 6671 | 341 | 0.1× |
| `expense_claim` | 9322 | 563 | 0.1× |
| **Mean** | **7997** | **452** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 13 | 1 | 6165 | 9.2 |
| 2 | PASS | — | 17 | 2 | 7794 | 10.1 |
| 3 | PASS | — | 13 | 1 | 6054 | 8.7 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 341 | 0.7 |
| 2 | PASS | — | 1 | 0 | 341 | 0.8 |
| 3 | PASS | — | 1 | 0 | 341 | 1.1 |

### expense_claim / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 9464 | 11.8 |
| 2 | PASS | — | 17 | 2 | 8987 | 10.6 |
| 3 | PASS | — | 17 | 2 | 9516 | 11.8 |

### expense_claim / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 568 | 2.1 |
| 2 | PASS | — | 1 | 0 | 555 | 2.7 |
| 3 | PASS | — | 1 | 0 | 567 | 2.1 |

