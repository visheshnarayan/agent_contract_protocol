# Benchmark Run: 2026-04-11_132849_smoke-test-v2

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-11_132849_smoke-test-v2` |
| Date / Time | 2026-04-11 13:28:49 |
| Label | smoke-test-v2 |
| Backend | lm_studio |
| Model | backend default |
| Trials per (scenario × protocol) | 2 |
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
| `product_order_json` | 0.50 | 0.00 | +0.50 | **ACP** |
| `expense_claim` | 0.00 | 1.00 | -1.00 | **MCP** |
| **Mean** | **0.25** | **0.50** | **-0.25** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 2 | 1 | 1 | 1.00 | 1.00 |
| `product_order_json` | MCP | 2 | 2 | 0 | 0.00 | — |
| `expense_claim` | ACP | 2 | 1 | 1 | 1.00 | 1.00 |
| `expense_claim` | MCP | 2 | 2 | 0 | 1.00 | — |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 0.50 | 9.0 | 0.0 | 0.0 | 4252 | 38.9 |
| `product_order_json` | MCP | 0.00 | 6.0 | 3.0 | — | 5238 | 150.8 |
| `expense_claim` | ACP | 0.00 | 9.0 | 0.0 | 0.0 | 4360 | 41.2 |
| `expense_claim` | MCP | 1.00 | 4.5 | 2.5 | — | 3074 | 77.9 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 4252 | 5238 | 1.2× |
| `expense_claim` | 4360 | 3074 | 0.7× |
| **Mean** | **4306** | **4156** | **1.0×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 4422 | 43.2 |
| 2 | PASS | ×1 | 9 | 0 | 4081 | 34.7 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | ×1 | 6 | 3 | 4911 | 139.1 |
| 2 | FAIL | ×2 | 6 | 3 | 5565 | 162.5 |

### expense_claim / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 4320 | 40.9 |
| 2 | PASS | ×1 | 9 | 0 | 4399 | 41.6 |

### expense_claim / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 4 | 2 | 2578 | 66.3 |
| 2 | PASS | ×2 | 5 | 3 | 3571 | 89.5 |

## Failures

**product_order_json / ACP**
- trial 2: ORACLE_FAIL [noise×1]

**product_order_json / MCP**
- trial 1: FAILED [noise×1]
- trial 2: FAILED [noise×2]

**expense_claim / ACP**
- trial 1: ORACLE_FAIL [no noise]
- trial 2: ORACLE_FAIL [noise×1]

