# Benchmark Run: 2026-04-11_150116_validate-anthropic-baseline-v2

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-11_150116_validate-anthropic-baseline-v2` |
| Date / Time | 2026-04-11 15:01:16 |
| Label | validate-anthropic-baseline-v2 |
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
| `product_order_json` | ACP | 1.00 | 13.0 | 1.0 | 1.0 | 6030 | 8.8 |
| `product_order_json` | MCP | 1.00 | 2.0 | 0.0 | — | 342 | 1.0 |
| `expense_claim` | ACP | 1.00 | 13.0 | 1.0 | 1.0 | 7026 | 11.7 |
| `expense_claim` | MCP | 1.00 | 2.0 | 0.0 | — | 560 | 2.2 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 6030 | 342 | 0.1× |
| `expense_claim` | 7026 | 560 | 0.1× |
| **Mean** | **6528** | **451** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 13 | 1 | 6000 | 8.9 |
| 2 | PASS | — | 13 | 1 | 6022 | 8.6 |
| 3 | PASS | — | 13 | 1 | 6068 | 8.9 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 342 | 1.0 |
| 2 | PASS | — | 2 | 0 | 341 | 1.0 |
| 3 | PASS | — | 2 | 0 | 342 | 1.0 |

### expense_claim / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 13 | 1 | 6959 | 11.8 |
| 2 | PASS | — | 13 | 1 | 6958 | 11.5 |
| 3 | PASS | — | 13 | 1 | 7161 | 11.6 |

### expense_claim / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 556 | 1.7 |
| 2 | PASS | — | 2 | 0 | 556 | 1.8 |
| 3 | PASS | — | 2 | 0 | 567 | 3.0 |

