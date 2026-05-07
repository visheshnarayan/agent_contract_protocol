# Benchmark Run: 2026-04-10_215002_debug-test

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-10_215002_debug-test` |
| Date / Time | 2026-04-10 21:50:02 |
| Label | debug-test |
| Backend | lm_studio |
| Model | backend default |
| Trials per (scenario × protocol) | 1 |
| Noise rate (ε) | 0.0 |
| Noise seed base | 42 (seed = base + trial_index) |
| ACP max retries | 3 |
| ACP max negotiation rounds | 3 |
| MCP max retries | 3 |
| MCP helper agent | True |
| Scenarios | `product_order_json` |

## Task Completion Rate (TCR) — Overall

| Scenario | ACP TCR | MCP TCR | Δ (ACP − MCP) | Winner |
|---|---|---|---|---|
| `product_order_json` | 1.00 | 0.00 | +1.00 | **ACP** |
| **Mean** | **1.00** | **0.00** | **+1.00** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 1 | 0 | 1 | — | 1.00 |
| `product_order_json` | MCP | 1 | 0 | 1 | — | 0.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 1.00 | 9.0 | 0.0 | 0.0 | 643 | 160.1 |
| `product_order_json` | MCP | 0.00 | 6.0 | 3.0 | — | 4890 | 179.2 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 643 | 4890 | 7.6× |
| **Mean** | **643** | **4890** | **7.6×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 643 | 160.1 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 6 | 3 | 4890 | 179.2 |

## Failures

**product_order_json / MCP**
- trial 1: FAILED [no noise]

