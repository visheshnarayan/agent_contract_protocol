# Benchmark Run: 2026-04-10_222546_noise-sweep_iter1_nr01_mr3_mn3

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-10_222546_noise-sweep_iter1_nr01_mr3_mn3` |
| Date / Time | 2026-04-10 22:25:46 |
| Label | noise-sweep_iter1_nr01_mr3_mn3 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 3 |
| Noise rate (ε) | 0.1 |
| Noise seed base | 42 (seed = base + trial_index) |
| ACP max retries | 3 |
| ACP max negotiation rounds | 3 |
| MCP max retries | 3 |
| MCP helper agent | True |
| Scenarios | `product_order_json`, `user_profile_fetch`, `data_transform` |

## Task Completion Rate (TCR) — Overall

| Scenario | ACP TCR | MCP TCR | Δ (ACP − MCP) | Winner |
|---|---|---|---|---|
| `product_order_json` | 1.00 | 1.00 | +0.00 | Tied |
| `user_profile_fetch` | 1.00 | 1.00 | +0.00 | Tied |
| `data_transform` | 0.33 | 1.00 | -0.67 | **MCP** |
| **Mean** | **0.78** | **1.00** | **-0.22** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 3 | 2 | 1 | 1.00 | 1.00 |
| `product_order_json` | MCP | 3 | 1 | 2 | 1.00 | 1.00 |
| `user_profile_fetch` | ACP | 3 | 1 | 2 | 1.00 | 1.00 |
| `user_profile_fetch` | MCP | 3 | 1 | 2 | 1.00 | 1.00 |
| `data_transform` | ACP | 3 | 2 | 1 | 0.50 | 0.00 |
| `data_transform` | MCP | 3 | 2 | 1 | 1.00 | 1.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `product_order_json` | ACP | 1.00 | 15.7 | 1.7 | 1.7 | 3077 | 31.5 |
| `product_order_json` | MCP | 1.00 | 2.3 | 0.3 | — | 467 | 1.8 |
| `user_profile_fetch` | ACP | 1.00 | 10.3 | 0.3 | 0.3 | 1090 | 13.6 |
| `user_profile_fetch` | MCP | 1.00 | 2.3 | 0.3 | — | 417 | 1.7 |
| `data_transform` | ACP | 0.33 | 19.7 | 3.3 | 3.3 | 6449 | 47.1 |
| `data_transform` | MCP | 1.00 | 3.0 | 1.0 | — | 1221 | 5.5 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `product_order_json` | 3077 | 467 | 0.2× |
| `user_profile_fetch` | 1090 | 417 | 0.4× |
| `data_transform` | 6449 | 1221 | 0.2× |
| **Mean** | **3539** | **702** | **0.2×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### product_order_json / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 5144 | 51.4 |
| 2 | PASS | ×1 | 13 | 1 | 1948 | 16.3 |
| 3 | PASS | — | 13 | 1 | 2140 | 26.8 |

### product_order_json / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 341 | 3.0 |
| 2 | PASS | ×1 | 3 | 1 | 719 | 1.7 |
| 3 | PASS | — | 2 | 0 | 341 | 0.8 |

### user_profile_fetch / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 9 | 0 | 771 | 11.9 |
| 2 | PASS | ×1 | 13 | 1 | 1738 | 15.7 |
| 3 | PASS | — | 9 | 0 | 761 | 13.0 |

### user_profile_fetch / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 2 | 0 | 296 | 1.0 |
| 2 | PASS | ×1 | 3 | 1 | 660 | 3.3 |
| 3 | PASS | — | 2 | 0 | 296 | 0.9 |

### data_transform / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 5268 | 38.2 |
| 2 | FAIL | ×2 | 21 | 4 | 6869 | 51.7 |
| 3 | FAIL | — | 21 | 4 | 7211 | 51.4 |

### data_transform / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 3 | 1 | 1237 | 8.6 |
| 2 | PASS | ×1 | 3 | 1 | 1216 | 3.4 |
| 3 | PASS | — | 3 | 1 | 1210 | 4.6 |

## Failures

**data_transform / ACP**
- trial 2: ABORTED [noise×2]
- trial 3: ABORTED [no noise]

