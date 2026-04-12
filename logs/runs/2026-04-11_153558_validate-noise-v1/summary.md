# Benchmark Run: 2026-04-11_153558_validate-noise-v1

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-11_153558_validate-noise-v1` |
| Date / Time | 2026-04-11 15:35:58 |
| Label | validate-noise-v1 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 5 |
| Noise rate (ε) | 0.2 |
| Noise seed base | 42 (seed = base + trial_index) |
| ACP max retries | 3 |
| ACP max negotiation rounds | 3 |
| MCP max retries | 3 |
| MCP helper agent | True |
| MCP rule repair | False |
| Scenarios | `product_order_json`, `expense_claim` |

## Task Completion Rate (TCR) — Overall

| Scenario | ACP TCR | MCP TCR | Δ (ACP − MCP) | Winner |
|---|---|---|---|---|
| `product_order_json` | 0.80 | 0.00 | +0.80 | **ACP** |
| `expense_claim` | 0.40 | 0.00 | +0.40 | **ACP** |
| **Mean** | **0.60** | **0.00** | **+0.60** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 5 | 3 | 2 | 0.67 | 1.00 |
| `product_order_json` | MCP | 5 | 4 | 1 | 0.00 | 0.00 |
| `expense_claim` | ACP | 5 | 3 | 2 | 0.33 | 0.50 |
| `expense_claim` | MCP | 5 | 4 | 1 | 0.00 | 0.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 0.80 | 16.2 | 2.0 | 2.0 | 7507 | 10.2 |
| `product_order_json` | MCP | 0.00 | 6.0 | 3.0 | — | 1838 | 4.4 |
| `expense_claim` | ACP | 0.40 | 19.4 | 3.2 | 3.2 | 10987 | 11.7 |
| `expense_claim` | MCP | 0.00 | 6.0 | 3.0 | — | 3450 | 8.0 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 7507 | 1838 | 0.2× |
| `expense_claim` | 10987 | 3450 | 0.3× |
| **Mean** | **9247** | **2644** | **0.3×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 13 | 1 | 6173 | 9.4 |
| 2 | FAIL | ×2 | 21 | 4 | 8610 | 8.9 |
| 3 | PASS | — | 17 | 2 | 8327 | 12.7 |
| 4 | PASS | ×1 | 17 | 2 | 8322 | 10.6 |
| 5 | PASS | — | 13 | 1 | 6102 | 9.4 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | ×1 | 6 | 3 | 1852 | 4.6 |
| 2 | FAIL | ×2 | 6 | 3 | 1843 | 4.1 |
| 3 | FAIL | ×1 | 6 | 3 | 1847 | 4.2 |
| 4 | FAIL | ×2 | 6 | 3 | 1804 | 4.5 |
| 5 | FAIL | — | 6 | 3 | 1844 | 4.4 |

### expense_claim / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | ×1 | 21 | 4 | 11841 | 10.9 |
| 2 | FAIL | ×2 | 21 | 4 | 11987 | 12.6 |
| 3 | PASS | — | 17 | 2 | 9939 | 12.8 |
| 4 | PASS | ×1 | 17 | 2 | 9180 | 10.6 |
| 5 | FAIL | — | 21 | 4 | 11988 | 11.7 |

### expense_claim / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | ×1 | 6 | 3 | 3456 | 8.1 |
| 2 | FAIL | ×2 | 6 | 3 | 3456 | 8.2 |
| 3 | FAIL | ×1 | 6 | 3 | 3525 | 7.9 |
| 4 | FAIL | ×2 | 6 | 3 | 3356 | 8.1 |
| 5 | FAIL | — | 6 | 3 | 3456 | 7.9 |

## Failures

**product_order_json / ACP**
- trial 2: ABORTED [noise×2]

**product_order_json / MCP**
- trial 1: FAILED [noise×1]
- trial 2: FAILED [noise×2]
- trial 3: FAILED [noise×1]
- trial 4: FAILED [noise×2]
- trial 5: FAILED [no noise]

**expense_claim / ACP**
- trial 1: ABORTED [noise×1]
- trial 2: ABORTED [noise×2]
- trial 5: ABORTED [no noise]

**expense_claim / MCP**
- trial 1: FAILED [noise×1]
- trial 2: FAILED [noise×2]
- trial 3: FAILED [noise×1]
- trial 4: FAILED [noise×2]
- trial 5: FAILED [no noise]

