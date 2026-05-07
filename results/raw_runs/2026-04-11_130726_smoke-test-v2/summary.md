# Benchmark Run: 2026-04-11_130726_smoke-test-v2

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-11_130726_smoke-test-v2` |
| Date / Time | 2026-04-11 13:07:26 |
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
| `product_order_json` | 0.00 | 0.00 | +0.00 | Tied |
| `expense_claim` | 0.00 | 1.00 | -1.00 | **MCP** |
| **Mean** | **0.00** | **0.50** | **-0.50** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 2 | 0 | 2 | — | 0.00 |
| `product_order_json` | MCP | 2 | 2 | 0 | 0.00 | — |
| `expense_claim` | ACP | 2 | 0 | 2 | — | 0.00 |
| `expense_claim` | MCP | 2 | 2 | 0 | 1.00 | — |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 0.00 | 1.0 | 0.0 | 0.0 | 0 | 0.0 |
| `product_order_json` | MCP | 0.00 | 6.0 | 3.0 | — | 4716 | 130.3 |
| `expense_claim` | ACP | 0.00 | 1.0 | 0.0 | 0.0 | 0 | 0.0 |
| `expense_claim` | MCP | 1.00 | 4.0 | 2.0 | — | 2492 | 62.2 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 0 | 4716 | nan× |
| `expense_claim` | 0 | 2492 | nan× |
| **Mean** | **0** | **3604** | **nan×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 1 | 0 | 0 | 0.0 |
| 2 | FAIL | — | 1 | 0 | 0 | 0.0 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | ×1 | 6 | 3 | 4815 | 133.3 |
| 2 | FAIL | ×2 | 6 | 3 | 4618 | 127.4 |

### expense_claim / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 1 | 0 | 0 | 0.0 |
| 2 | FAIL | — | 1 | 0 | 0 | 0.0 |

### expense_claim / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 4 | 2 | 2527 | 63.8 |
| 2 | PASS | ×1 | 4 | 2 | 2456 | 60.6 |

## Failures

**product_order_json / ACP**
- trial 1: EXCEPTION [no noise] — Object of type function is not JSON serializable
- trial 2: EXCEPTION [no noise] — Object of type function is not JSON serializable

**product_order_json / MCP**
- trial 1: FAILED [noise×1]
- trial 2: FAILED [noise×2]

**expense_claim / ACP**
- trial 1: EXCEPTION [no noise] — Object of type function is not JSON serializable
- trial 2: EXCEPTION [no noise] — Object of type function is not JSON serializable

