# Benchmark Run: 2026-04-11_163225_validate-anthropic-baseline-v2

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-11_163225_validate-anthropic-baseline-v2` |
| Date / Time | 2026-04-11 16:32:25 |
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
| `expense_claim` | 0.00 | 1.00 | -1.00 | **MCP** |
| **Mean** | **0.50** | **1.00** | **-0.50** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 3 | 0 | 3 | — | 1.00 |
| `product_order_json` | MCP | 3 | 0 | 3 | — | 1.00 |
| `expense_claim` | ACP | 3 | 0 | 3 | — | 0.00 |
| `expense_claim` | MCP | 3 | 0 | 3 | — | 1.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 1.00 | 13.0 | 1.0 | 1.0 | 6119 | 9.4 |
| `product_order_json` | MCP | 1.00 | 1.0 | 0.0 | — | 341 | 1.0 |
| `expense_claim` | ACP | 0.00 | 21.0 | 4.0 | 4.0 | 11689 | 11.4 |
| `expense_claim` | MCP | 1.00 | 1.0 | 0.0 | — | 564 | 2.0 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 6119 | 341 | 0.1× |
| `expense_claim` | 11689 | 564 | 0.0× |
| **Mean** | **8904** | **452** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 13 | 1 | 6155 | 8.7 |
| 2 | PASS | — | 13 | 1 | 6086 | 9.5 |
| 3 | PASS | — | 13 | 1 | 6115 | 9.9 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 341 | 1.0 |
| 2 | PASS | — | 1 | 0 | 341 | 1.0 |
| 3 | PASS | — | 1 | 0 | 341 | 1.1 |

### expense_claim / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 21 | 4 | 11976 | 11.9 |
| 2 | FAIL | — | 21 | 4 | 11273 | 11.1 |
| 3 | FAIL | — | 21 | 4 | 11818 | 11.0 |

### expense_claim / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 556 | 1.9 |
| 2 | PASS | — | 1 | 0 | 567 | 1.9 |
| 3 | PASS | — | 1 | 0 | 568 | 2.0 |

## Failures

**expense_claim / ACP**
- trial 1: ABORTED [no noise]
- trial 2: ABORTED [no noise]
- trial 3: ABORTED [no noise]

