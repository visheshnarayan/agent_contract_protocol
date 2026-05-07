# Benchmark Run: 2026-05-06_124603_v7b-smoke

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-05-06_124603_v7b-smoke` |
| Date / Time | 2026-05-06 12:46:03 |
| Label | v7b-smoke |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 1 |
| Noise rate (ε) | 0.2 |
| Noise seed base | 42 (seed = base + trial_index) |
| ACP max retries | 3 |
| ACP max negotiation rounds | 3 |
| MCP max retries | 3 |
| MCP helper agent | True |
| MCP rule repair | True |
| Noise model | per_session |
| Scenarios | `v7b_docstring_generation` |

## Task Completion Rate (TCR) — Overall

| Scenario | ACP TCR | MCP TCR | Δ (ACP − MCP) | Winner |
|---|---|---|---|---|
| `v7b_docstring_generation` | 1.00 | 1.00 | +0.00 | Tied |
| **Mean** | **1.00** | **1.00** | **+0.00** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `v7b_docstring_generation` | ACP | 1 | 0 | 1 | — | 1.00 |
| `v7b_docstring_generation` | MCP | 1 | 0 | 1 | — | 1.00 |

## Confusion Matrix

**TP** = committed + oracle passed  **FP** = committed + oracle failed (wrong answer committed — critical MCP risk)  **FN** = aborted + oracle would pass last output (Strictness Tax)  **TN** = aborted + oracle also fails (correct abort)

| Scenario | Protocol | TP | FP | FN | TN | Precision | Recall | FP Rate |
|---|---|---|---|---|---|---|---|---|
| `v7b_docstring_generation` | ACP | 1 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `v7b_docstring_generation` | MCP | 1 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `v7b_docstring_generation` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 8017 | 15.0 |
| `v7b_docstring_generation` | MCP | 1.00 | 1.0 | 0.0 | — | 337 | 1.3 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `v7b_docstring_generation` | 8017 | 337 | 0.0× |
| **Mean** | **8017** | **337** | **0.0×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### v7b_docstring_generation / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 8017 | 15.0 |

### v7b_docstring_generation / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 337 | 1.3 |

