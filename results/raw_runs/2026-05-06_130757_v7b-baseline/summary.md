# Benchmark Run: 2026-05-06_130757_v7b-baseline

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-05-06_130757_v7b-baseline` |
| Date / Time | 2026-05-06 13:07:57 |
| Label | v7b-baseline |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 3 |
| Noise rate (ε) | 0.0 |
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
| `v7b_docstring_generation` | 0.67 | 1.00 | -0.33 | **MCP** |
| `v7b_function_explanation` | 0.33 | 1.00 | -0.67 | **MCP** |
| **Mean** | **0.50** | **1.00** | **-0.50** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `v7b_docstring_generation` | ACP | 3 | 0 | 3 | — | 1.00 |
| `v7b_docstring_generation` | MCP | 3 | 0 | 3 | — | 1.00 |
| `v7b_function_explanation` | ACP | 3 | 0 | 3 | — | 0.33 |
| `v7b_function_explanation` | MCP | 3 | 0 | 3 | — | 1.00 |

## Confusion Matrix

**TP** = committed + oracle passed  **FP** = committed + oracle failed (wrong answer committed — critical MCP risk)  **FN** = aborted + oracle would pass last output (Strictness Tax)  **TN** = aborted + oracle also fails (correct abort)

| Scenario | Protocol | TP | FP | FN | TN | Precision | Recall | FP Rate |
|---|---|---|---|---|---|---|---|---|
| `v7b_docstring_generation` | ACP | 2 | 1 | 0 | 0 | 0.67 | 1.00 | 0.33 |
| `v7b_docstring_generation` | MCP | 3 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `v7b_function_explanation` | ACP | 1 | 0 | 1 | 1 | 1.00 | 0.50 | 0.00 |
| `v7b_function_explanation` | MCP | 3 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `v7b_docstring_generation` | ACP | 0.67 | 17.0 | 2.0 | 2.0 | 7686 | 12.5 |
| `v7b_docstring_generation` | MCP | 1.00 | 1.0 | 0.0 | — | 333 | 1.3 |
| `v7b_function_explanation` | ACP | 0.33 | 21.0 | 3.7 | 3.7 | 10596 | 15.2 |
| `v7b_function_explanation` | MCP | 1.00 | 1.0 | 0.0 | — | 329 | 1.5 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `v7b_docstring_generation` | 7686 | 333 | 0.0× |
| `v7b_function_explanation` | 10596 | 329 | 0.0× |
| **Mean** | **9141** | **331** | **0.0×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### v7b_docstring_generation / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 7426 | 11.4 |
| 2 | PASS | — | 17 | 2 | 7519 | 12.0 |
| 3 | PASS | — | 17 | 2 | 8112 | 14.2 |

### v7b_docstring_generation / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 332 | 1.3 |
| 2 | PASS | — | 1 | 0 | 335 | 1.2 |
| 3 | PASS | — | 1 | 0 | 331 | 1.3 |

### v7b_function_explanation / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 21 | 4 | 10641 | 16.7 |
| 2 | FAIL | — | 21 | 4 | 10582 | 14.1 |
| 3 | PASS | — | 21 | 3 | 10564 | 14.7 |

### v7b_function_explanation / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 328 | 1.3 |
| 2 | PASS | — | 1 | 0 | 331 | 1.6 |
| 3 | PASS | — | 1 | 0 | 329 | 1.5 |

## Failures

**v7b_docstring_generation / ACP**
- trial 3: ORACLE_FAIL [no noise]

**v7b_function_explanation / ACP**
- trial 1: ABORTED [no noise]
- trial 2: ABORTED [no noise]

