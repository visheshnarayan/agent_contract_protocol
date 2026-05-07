# Benchmark Run: 2026-04-11_165439_validate-baseline-v3-noise

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-11_165439_validate-baseline-v3-noise` |
| Date / Time | 2026-04-11 16:54:39 |
| Label | validate-baseline-v3-noise |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 3 |
| Noise rate (ε) | 0.2 |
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
| `expense_claim` | 0.33 | 1.00 | -0.67 | **MCP** |
| **Mean** | **0.67** | **1.00** | **-0.33** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 3 | 2 | 1 | 1.00 | 1.00 |
| `product_order_json` | MCP | 3 | 1 | 2 | 1.00 | 1.00 |
| `expense_claim` | ACP | 3 | 2 | 1 | 0.00 | 1.00 |
| `expense_claim` | MCP | 3 | 1 | 2 | 1.00 | 1.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 1.00 | 15.7 | 1.7 | 1.7 | 7558 | 10.4 |
| `product_order_json` | MCP | 1.00 | 1.3 | 0.3 | — | 467 | 1.4 |
| `expense_claim` | ACP | 0.33 | 19.7 | 3.3 | 3.3 | 10861 | 12.1 |
| `expense_claim` | MCP | 1.00 | 1.3 | 0.3 | — | 805 | 2.5 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 7558 | 467 | 0.1× |
| `expense_claim` | 10861 | 805 | 0.1× |
| **Mean** | **9209** | **636** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 8967 | 11.9 |
| 2 | PASS | ×1 | 17 | 2 | 7649 | 10.4 |
| 3 | PASS | — | 13 | 1 | 6057 | 8.9 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 341 | 0.9 |
| 2 | PASS | ×1 | 2 | 1 | 719 | 1.9 |
| 3 | PASS | — | 1 | 0 | 341 | 1.4 |

### expense_claim / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | ×1 | 21 | 4 | 11550 | 11.7 |
| 2 | FAIL | ×2 | 21 | 4 | 12002 | 12.7 |
| 3 | PASS | — | 17 | 2 | 9030 | 12.0 |

### expense_claim / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 563 | 1.8 |
| 2 | PASS | ×1 | 2 | 1 | 1284 | 3.7 |
| 3 | PASS | — | 1 | 0 | 568 | 2.1 |

## Failures

**expense_claim / ACP**
- trial 1: ABORTED [noise×1]
- trial 2: ABORTED [noise×2]

