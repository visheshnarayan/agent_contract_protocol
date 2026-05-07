# Benchmark Run: 2026-04-20_180413_v4-fp-mech-tool

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-20_180413_v4-fp-mech-tool` |
| Date / Time | 2026-04-20 18:04:13 |
| Label | v4-fp-mech-tool |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 5 |
| Noise rate (ε) | 1.0 |
| Noise seed base | 42 (seed = base + trial_index) |
| ACP max retries | 3 |
| ACP max negotiation rounds | 3 |
| MCP max retries | 3 |
| MCP helper agent | True |
| MCP rule repair | True |
| Noise model | per_session |
| Scenarios | `toolbench_weather_pipeline` |

## Task Completion Rate (TCR) — Overall

| Scenario | ACP TCR | MCP TCR | Δ (ACP − MCP) | Winner |
|---|---|---|---|---|
| `toolbench_weather_pipeline` | 1.00 | 1.00 | +0.00 | Tied |
| **Mean** | **1.00** | **1.00** | **+0.00** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `toolbench_weather_pipeline` | ACP | 5 | 5 | 0 | 1.00 | — |
| `toolbench_weather_pipeline` | MCP | 5 | 5 | 0 | 1.00 | — |

## Confusion Matrix

**TP** = committed + oracle passed  **FP** = committed + oracle failed (wrong answer committed — critical MCP risk)  **FN** = aborted + oracle would pass last output (Strictness Tax)  **TN** = aborted + oracle also fails (correct abort)

| Scenario | Protocol | TP | FP | FN | TN | Precision | Recall | FP Rate |
|---|---|---|---|---|---|---|---|---|
| `toolbench_weather_pipeline` | ACP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `toolbench_weather_pipeline` | MCP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `toolbench_weather_pipeline` | ACP | 1.00 | 16.2 | 1.8 | 1.8 | 7278 | 10.2 |
| `toolbench_weather_pipeline` | MCP | 1.00 | 1.8 | 0.8 | — | 1019 | 2.3 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `toolbench_weather_pipeline` | 7278 | 1019 | 0.1× |
| **Mean** | **7278** | **1019** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### toolbench_weather_pipeline / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 7651 | 10.0 |
| 2 | PASS | ×1 | 17 | 2 | 7727 | 10.3 |
| 3 | PASS | ×1 | 13 | 1 | 5759 | 8.7 |
| 4 | PASS | ×1 | 17 | 2 | 7673 | 12.3 |
| 5 | PASS | ×1 | 17 | 2 | 7580 | 9.9 |

### toolbench_weather_pipeline / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 2 | 1 | 1135 | 3.0 |
| 2 | PASS | ×1 | 1 | 0 | 547 | 1.0 |
| 3 | PASS | ×1 | 2 | 1 | 1135 | 3.0 |
| 4 | PASS | ×1 | 2 | 1 | 1138 | 1.9 |
| 5 | PASS | ×1 | 2 | 1 | 1138 | 2.7 |

