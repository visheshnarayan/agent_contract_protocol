# Benchmark Run: 2026-04-11_105406_smoke-test-oracle

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-11_105406_smoke-test-oracle` |
| Date / Time | 2026-04-11 10:54:06 |
| Label | smoke-test-oracle |
| Backend | lm_studio |
| Model | backend default |
| Trials per (scenario × protocol) | 2 |
| Noise rate (ε) | 0.0 |
| Noise seed base | 42 (seed = base + trial_index) |
| ACP max retries | 3 |
| ACP max negotiation rounds | 3 |
| MCP max retries | 3 |
| MCP helper agent | True |
| Scenarios | `invoice_generator`, `product_order_json` |

## Task Completion Rate (TCR) — Overall

| Scenario | ACP TCR | MCP TCR | Δ (ACP − MCP) | Winner |
|---|---|---|---|---|
| `invoice_generator` | 0.00 | 0.00 | +0.00 | Tied |
| `product_order_json` | 0.00 | 0.00 | +0.00 | Tied |
| **Mean** | **0.00** | **0.00** | **+0.00** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `invoice_generator` | ACP | 2 | 0 | 2 | — | 0.00 |
| `invoice_generator` | MCP | 2 | 0 | 2 | — | 0.00 |
| `product_order_json` | ACP | 2 | 0 | 2 | — | 0.00 |
| `product_order_json` | MCP | 2 | 0 | 2 | — | 0.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `invoice_generator` | ACP | 0.00 | 1.0 | 0.0 | 0.0 | 0 | 0.0 |
| `invoice_generator` | MCP | 0.00 | 6.0 | 3.0 | — | 5308 | 139.9 |
| `product_order_json` | ACP | 0.00 | 1.0 | 0.0 | 0.0 | 0 | 0.0 |
| `product_order_json` | MCP | 0.00 | 6.0 | 3.0 | — | 4890 | 133.2 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `invoice_generator` | 0 | 5308 | nan× |
| `product_order_json` | 0 | 4890 | nan× |
| **Mean** | **0** | **5099** | **nan×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### invoice_generator / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 1 | 0 | 0 | 0.0 |
| 2 | FAIL | — | 1 | 0 | 0 | 0.0 |

### invoice_generator / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 6 | 3 | 5467 | 147.4 |
| 2 | FAIL | — | 6 | 3 | 5149 | 132.5 |

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 1 | 0 | 0 | 0.0 |
| 2 | FAIL | — | 1 | 0 | 0 | 0.0 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 6 | 3 | 5024 | 138.8 |
| 2 | FAIL | — | 6 | 3 | 4756 | 127.6 |

## Failures

**invoice_generator / ACP**
- trial 1: ABORTED [no noise]
- trial 2: ABORTED [no noise]

**invoice_generator / MCP**
- trial 1: FAILED [no noise]
- trial 2: FAILED [no noise]

**product_order_json / ACP**
- trial 1: ABORTED [no noise]
- trial 2: ABORTED [no noise]

**product_order_json / MCP**
- trial 1: FAILED [no noise]
- trial 2: FAILED [no noise]

