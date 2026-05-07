# Benchmark Run: 2026-04-11_142202_validate-anthropic-baseline

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-11_142202_validate-anthropic-baseline` |
| Date / Time | 2026-04-11 14:22:02 |
| Label | validate-anthropic-baseline |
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
| `product_order_json` | 0.33 | 1.00 | -0.67 | **MCP** |
| `expense_claim` | 0.00 | 1.00 | -1.00 | **MCP** |
| **Mean** | **0.17** | **1.00** | **-0.83** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 3 | 0 | 3 | — | 0.33 |
| `product_order_json` | MCP | 3 | 0 | 3 | — | 1.00 |
| `expense_claim` | ACP | 3 | 0 | 3 | — | 0.00 |
| `expense_claim` | MCP | 3 | 0 | 3 | — | 1.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 0.33 | 19.7 | 3.3 | 3.3 | 8120 | 11.6 |
| `product_order_json` | MCP | 1.00 | 2.0 | 0.0 | — | 341 | 0.9 |
| `expense_claim` | ACP | 0.00 | 21.0 | 4.0 | 4.0 | 8742 | 12.1 |
| `expense_claim` | MCP | 1.00 | 2.0 | 0.0 | — | 555 | 2.0 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 8120 | 341 | 0.0× |
| `expense_claim` | 8742 | 555 | 0.1× |
| **Mean** | **8431** | **448** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 8129 | 11.7 |
| 2 | FAIL | — | 21 | 4 | 8083 | 11.4 |
| 3 | FAIL | — | 21 | 4 | 8149 | 11.7 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 342 | 0.9 |
| 2 | PASS | — | 2 | 0 | 341 | 0.8 |
| 3 | PASS | — | 2 | 0 | 341 | 0.9 |

### expense_claim / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 21 | 4 | 8598 | 11.5 |
| 2 | FAIL | — | 21 | 4 | 8874 | 13.2 |
| 3 | FAIL | — | 21 | 4 | 8755 | 11.7 |

### expense_claim / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 556 | 2.2 |
| 2 | PASS | — | 2 | 0 | 556 | 1.9 |
| 3 | PASS | — | 2 | 0 | 552 | 1.8 |

## Failures

**product_order_json / ACP**
- trial 2: ABORTED [no noise]
- trial 3: ABORTED [no noise]

**expense_claim / ACP**
- trial 1: ABORTED [no noise]
- trial 2: ABORTED [no noise]
- trial 3: ABORTED [no noise]

