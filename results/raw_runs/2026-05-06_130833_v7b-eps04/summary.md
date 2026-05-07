# Benchmark Run: 2026-05-06_130833_v7b-eps04

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-05-06_130833_v7b-eps04` |
| Date / Time | 2026-05-06 13:08:33 |
| Label | v7b-eps04 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 5 |
| Noise rate (ε) | 0.4 |
| Noise seed base | 42 (seed = base + trial_index) |
| ACP max retries | 3 |
| ACP max negotiation rounds | 3 |
| MCP max retries | 3 |
| MCP helper agent | True |
| MCP rule repair | True |
| Noise model | per_session |
| Scenarios | `v7b_docstring_generation`, `v7b_function_explanation` |

## Task Completion Rate (TCR) — Overall

| Scenario | ACP TCR | MCP TCR | Δ (ACP − MCP) | Winner |
|---|---|---|---|---|
| `v7b_docstring_generation` | 0.60 | 0.60 | +0.00 | Tied |
| `v7b_function_explanation` | 0.20 | 0.60 | -0.40 | **MCP** |
| **Mean** | **0.40** | **0.60** | **-0.20** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `v7b_docstring_generation` | ACP | 5 | 3 | 2 | 1.00 | 1.00 |
| `v7b_docstring_generation` | MCP | 5 | 2 | 3 | 1.00 | 1.00 |
| `v7b_function_explanation` | ACP | 5 | 5 | 0 | 0.40 | — |
| `v7b_function_explanation` | MCP | 5 | 2 | 3 | 1.00 | 1.00 |

## Confusion Matrix

**TP** = committed + oracle passed  **FP** = committed + oracle failed (wrong answer committed — critical MCP risk)  **FN** = aborted + oracle would pass last output (Strictness Tax)  **TN** = aborted + oracle also fails (correct abort)

| Scenario | Protocol | TP | FP | FN | TN | Precision | Recall | FP Rate |
|---|---|---|---|---|---|---|---|---|
| `v7b_docstring_generation` | ACP | 3 | 2 | 0 | 0 | 0.60 | 1.00 | 0.40 |
| `v7b_docstring_generation` | MCP | 3 | 2 | 0 | 0 | 0.60 | 1.00 | 0.40 |
| `v7b_function_explanation` | ACP | 1 | 1 | 0 | 3 | 0.50 | 1.00 | 0.20 |
| `v7b_function_explanation` | MCP | 3 | 2 | 0 | 0 | 0.60 | 1.00 | 0.40 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `v7b_docstring_generation` | ACP | 0.60 | 18.6 | 2.4 | 2.4 | 9603 | 15.9 |
| `v7b_docstring_generation` | MCP | 0.60 | 1.0 | 0.0 | — | 336 | 1.3 |
| `v7b_function_explanation` | ACP | 0.20 | 19.4 | 3.2 | 3.2 | 9765 | 15.0 |
| `v7b_function_explanation` | MCP | 0.60 | 1.0 | 0.0 | — | 329 | 1.4 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `v7b_docstring_generation` | 9603 | 336 | 0.0× |
| `v7b_function_explanation` | 9765 | 329 | 0.0× |
| **Mean** | **9684** | **332** | **0.0×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### v7b_docstring_generation / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 7997 | 15.0 |
| 2 | PASS | — | 17 | 2 | 7471 | 13.6 |
| 3 | PASS | ×1 | 17 | 2 | 8917 | 15.6 |
| 4 | PASS | ×1 | 21 | 3 | 11868 | 17.6 |
| 5 | PASS | ×1 | 21 | 3 | 11761 | 17.8 |

### v7b_docstring_generation / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 340 | 1.3 |
| 2 | PASS | — | 1 | 0 | 336 | 1.3 |
| 3 | PASS | — | 1 | 0 | 336 | 1.3 |
| 4 | PASS | ×1 | 1 | 0 | 331 | 1.2 |
| 5 | PASS | ×1 | 1 | 0 | 336 | 1.3 |

### v7b_function_explanation / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | ×1 | 21 | 4 | 10680 | 14.9 |
| 2 | FAIL | ×1 | 21 | 4 | 10602 | 15.6 |
| 3 | PASS | ×1 | 17 | 2 | 8572 | 15.5 |
| 4 | PASS | ×1 | 17 | 2 | 8532 | 14.0 |
| 5 | FAIL | ×1 | 21 | 4 | 10437 | 15.0 |

### v7b_function_explanation / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 329 | 1.3 |
| 2 | PASS | ×1 | 1 | 0 | 328 | 1.3 |
| 3 | PASS | — | 1 | 0 | 328 | 1.3 |
| 4 | PASS | — | 1 | 0 | 331 | 1.5 |
| 5 | PASS | — | 1 | 0 | 328 | 1.5 |

## Failures

**v7b_docstring_generation / ACP**
- trial 4: ORACLE_FAIL [noise×1]
- trial 5: ORACLE_FAIL [noise×1]

**v7b_docstring_generation / MCP**
- trial 4: ORACLE_FAIL [noise×1]
- trial 5: ORACLE_FAIL [noise×1]

**v7b_function_explanation / ACP**
- trial 1: ABORTED [noise×1]
- trial 2: ABORTED [noise×1]
- trial 3: ORACLE_FAIL [noise×1]
- trial 5: ABORTED [noise×1]

**v7b_function_explanation / MCP**
- trial 1: ORACLE_FAIL [noise×1]
- trial 2: ORACLE_FAIL [noise×1]

