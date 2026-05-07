# Benchmark Run: 2026-04-11_145410_validate-anthropic-baseline-v2

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-11_145410_validate-anthropic-baseline-v2` |
| Date / Time | 2026-04-11 14:54:10 |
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
| `product_order_json` | 0.67 | 1.00 | -0.33 | **MCP** |
| `expense_claim` | 0.00 | 1.00 | -1.00 | **MCP** |
| **Mean** | **0.33** | **1.00** | **-0.67** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 3 | 0 | 3 | — | 0.67 |
| `product_order_json` | MCP | 3 | 0 | 3 | — | 1.00 |
| `expense_claim` | ACP | 3 | 0 | 3 | — | 0.00 |
| `expense_claim` | MCP | 3 | 0 | 3 | — | 1.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 0.67 | 19.7 | 3.0 | 3.0 | 7344 | 10.3 |
| `product_order_json` | MCP | 1.00 | 2.0 | 0.0 | — | 341 | 1.5 |
| `expense_claim` | ACP | 0.00 | 21.0 | 4.0 | 4.0 | 8431 | 11.6 |
| `expense_claim` | MCP | 1.00 | 2.0 | 0.0 | — | 556 | 1.9 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 7344 | 341 | 0.0× |
| `expense_claim` | 8431 | 556 | 0.1× |
| **Mean** | **7888** | **449** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 7076 | 10.3 |
| 2 | FAIL | — | 21 | 4 | 6877 | 8.3 |
| 3 | PASS | — | 21 | 3 | 8080 | 12.2 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 342 | 0.9 |
| 2 | PASS | — | 2 | 0 | 341 | 0.8 |
| 3 | PASS | — | 2 | 0 | 341 | 2.7 |

### expense_claim / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 21 | 4 | 8393 | 11.3 |
| 2 | FAIL | — | 21 | 4 | 8359 | 11.1 |
| 3 | FAIL | — | 21 | 4 | 8542 | 12.2 |

### expense_claim / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 556 | 1.8 |
| 2 | PASS | — | 2 | 0 | 556 | 2.0 |
| 3 | PASS | — | 2 | 0 | 556 | 1.8 |

## Failures

**product_order_json / ACP**
- trial 2: ABORTED [no noise]

**expense_claim / ACP**
- trial 1: ABORTED [no noise]
- trial 2: ABORTED [no noise]
- trial 3: ABORTED [no noise]

