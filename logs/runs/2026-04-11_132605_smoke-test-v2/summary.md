# Benchmark Run: 2026-04-11_132605_smoke-test-v2

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-11_132605_smoke-test-v2` |
| Date / Time | 2026-04-11 13:26:05 |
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
| `expense_claim` | 0.00 | 0.00 | +0.00 | Tied |
| **Mean** | **0.00** | **0.00** | **+0.00** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 2 | 0 | 2 | — | — |
| `product_order_json` | MCP | 2 | 0 | 2 | — | — |
| `expense_claim` | ACP | 2 | 0 | 2 | — | — |
| `expense_claim` | MCP | 2 | 0 | 2 | — | — |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 0.00 | 0.0 | 0.0 | 0.0 | 0 | 0.0 |
| `product_order_json` | MCP | 0.00 | 0.0 | 0.0 | — | 0 | 0.0 |
| `expense_claim` | ACP | 0.00 | 0.0 | 0.0 | 0.0 | 0 | 0.0 |
| `expense_claim` | MCP | 0.00 | 0.0 | 0.0 | — | 0 | 0.0 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 0 | 0 | nan× |
| `expense_claim` | 0 | 0 | nan× |
| **Mean** | **0** | **0** | **nan×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

## Failures

**product_order_json / ACP**
- trial 1: exception — No module named 'openai'
- trial 2: exception — No module named 'openai'

**product_order_json / MCP**
- trial 1: exception — No module named 'openai'
- trial 2: exception — No module named 'openai'

**expense_claim / ACP**
- trial 1: exception — No module named 'openai'
- trial 2: exception — No module named 'openai'

**expense_claim / MCP**
- trial 1: exception — No module named 'openai'
- trial 2: exception — No module named 'openai'

