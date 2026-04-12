# Benchmark Run: 2026-04-11_134553_smoke-test-v3

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-11_134553_smoke-test-v3` |
| Date / Time | 2026-04-11 13:45:53 |
| Label | smoke-test-v3 |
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
| `expense_claim` | 0.50 | 0.00 | +0.50 | **ACP** |
| **Mean** | **0.50** | **0.00** | **+0.50** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 2 | 2 | 0 | 0.50 | — |
| `product_order_json` | MCP | 2 | 2 | 0 | 0.00 | — |
| `expense_claim` | ACP | 2 | 2 | 0 | 0.50 | — |
| `expense_claim` | MCP | 2 | 2 | 0 | 0.00 | — |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 0.50 | 17.0 | 2.5 | 2.5 | 7832 | 68.8 |
| `product_order_json` | MCP | 0.00 | 6.0 | 3.0 | — | 4886 | 138.0 |
| `expense_claim` | ACP | 0.50 | 17.0 | 2.5 | 2.5 | 7258 | 68.7 |
| `expense_claim` | MCP | 0.00 | 6.0 | 3.0 | — | 5421 | 409.9 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 7832 | 4886 | 0.6× |
| `expense_claim` | 7258 | 5421 | 0.7× |
| **Mean** | **7544** | **5154** | **0.7×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | ×1 | 21 | 4 | 10592 | 93.8 |
| 2 | PASS | ×1 | 13 | 1 | 5071 | 43.7 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | ×1 | 6 | 3 | 4717 | 130.4 |
| 2 | FAIL | ×2 | 6 | 3 | 5055 | 145.7 |

### expense_claim / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | ×1 | 21 | 4 | 8443 | 77.1 |
| 2 | PASS | ×1 | 13 | 1 | 6072 | 60.3 |

### expense_claim / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | ×1 | 6 | 3 | 5615 | 628.6 |
| 2 | FAIL | ×2 | 6 | 3 | 5227 | 191.2 |

## Failures

**product_order_json / ACP**
- trial 1: ABORTED [noise×1]

**product_order_json / MCP**
- trial 1: FAILED [noise×1]
- trial 2: FAILED [noise×2]

**expense_claim / ACP**
- trial 1: ABORTED [noise×1]

**expense_claim / MCP**
- trial 1: FAILED [noise×1]
- trial 2: FAILED [noise×2]

