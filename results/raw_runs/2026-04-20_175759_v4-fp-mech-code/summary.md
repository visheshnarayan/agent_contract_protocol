# Benchmark Run: 2026-04-20_175759_v4-fp-mech-code

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-20_175759_v4-fp-mech-code` |
| Date / Time | 2026-04-20 17:57:59 |
| Label | v4-fp-mech-code |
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
| Scenarios | `humaneval_has_close_elements`, `humaneval_derivative`, `humaneval_fib4` |

## Task Completion Rate (TCR) — Overall

| Scenario | ACP TCR | MCP TCR | Δ (ACP − MCP) | Winner |
|---|---|---|---|---|
| `humaneval_has_close_elements` | 1.00 | 1.00 | +0.00 | Tied |
| `humaneval_derivative` | 1.00 | 1.00 | +0.00 | Tied |
| `humaneval_fib4` | 1.00 | 1.00 | +0.00 | Tied |
| **Mean** | **1.00** | **1.00** | **+0.00** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 5 | 5 | 0 | 1.00 | — |
| `humaneval_has_close_elements` | MCP | 5 | 5 | 0 | 1.00 | — |
| `humaneval_derivative` | ACP | 5 | 5 | 0 | 1.00 | — |
| `humaneval_derivative` | MCP | 5 | 5 | 0 | 1.00 | — |
| `humaneval_fib4` | ACP | 5 | 5 | 0 | 1.00 | — |
| `humaneval_fib4` | MCP | 5 | 5 | 0 | 1.00 | — |

## Confusion Matrix

**TP** = committed + oracle passed  **FP** = committed + oracle failed (wrong answer committed — critical MCP risk)  **FN** = aborted + oracle would pass last output (Strictness Tax)  **TN** = aborted + oracle also fails (correct abort)

| Scenario | Protocol | TP | FP | FN | TN | Precision | Recall | FP Rate |
|---|---|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_has_close_elements` | MCP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_derivative` | ACP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_derivative` | MCP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_fib4` | ACP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_fib4` | MCP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 6920 | 9.7 |
| `humaneval_has_close_elements` | MCP | 1.00 | 1.6 | 0.6 | — | 797 | 1.7 |
| `humaneval_derivative` | ACP | 1.00 | 19.4 | 2.6 | 2.6 | 8049 | 10.9 |
| `humaneval_derivative` | MCP | 1.00 | 1.6 | 0.6 | — | 782 | 1.6 |
| `humaneval_fib4` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 8814 | 10.7 |
| `humaneval_fib4` | MCP | 1.00 | 1.8 | 0.8 | — | 1335 | 3.1 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `humaneval_has_close_elements` | 6920 | 797 | 0.1× |
| `humaneval_derivative` | 8049 | 782 | 0.1× |
| `humaneval_fib4` | 8814 | 1335 | 0.2× |
| **Mean** | **7928** | **971** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### humaneval_has_close_elements / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 6828 | 8.7 |
| 2 | PASS | ×1 | 17 | 2 | 6821 | 9.6 |
| 3 | PASS | ×1 | 17 | 2 | 6746 | 8.6 |
| 4 | PASS | ×1 | 17 | 2 | 6806 | 8.4 |
| 5 | PASS | ×1 | 17 | 2 | 7398 | 13.0 |

### humaneval_has_close_elements / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 2 | 1 | 1013 | 2.2 |
| 2 | PASS | ×1 | 2 | 1 | 1016 | 2.0 |
| 3 | PASS | ×1 | 2 | 1 | 1013 | 1.9 |
| 4 | PASS | ×1 | 1 | 0 | 472 | 1.2 |
| 5 | PASS | ×1 | 1 | 0 | 472 | 1.2 |

### humaneval_derivative / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 8715 | 12.7 |
| 2 | PASS | ×1 | 17 | 2 | 7326 | 9.7 |
| 3 | PASS | ×1 | 21 | 3 | 8706 | 10.2 |
| 4 | PASS | ×1 | 21 | 3 | 8781 | 13.3 |
| 5 | PASS | ×1 | 17 | 2 | 6715 | 8.6 |

### humaneval_derivative / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 488 | 1.0 |
| 2 | PASS | ×1 | 2 | 1 | 979 | 1.6 |
| 3 | PASS | ×1 | 1 | 0 | 488 | 0.9 |
| 4 | PASS | ×1 | 2 | 1 | 979 | 2.4 |
| 5 | PASS | ×1 | 2 | 1 | 976 | 2.2 |

### humaneval_fib4 / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 8806 | 10.2 |
| 2 | PASS | ×1 | 17 | 2 | 8756 | 10.4 |
| 3 | PASS | ×1 | 17 | 2 | 8791 | 10.9 |
| 4 | PASS | ×1 | 17 | 2 | 8868 | 11.4 |
| 5 | PASS | ×1 | 17 | 2 | 8850 | 10.6 |

### humaneval_fib4 / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 2 | 1 | 1437 | 3.2 |
| 2 | PASS | ×1 | 2 | 1 | 1516 | 3.6 |
| 3 | PASS | ×1 | 2 | 1 | 1508 | 3.4 |
| 4 | PASS | ×1 | 1 | 0 | 721 | 2.1 |
| 5 | PASS | ×1 | 2 | 1 | 1494 | 3.2 |

