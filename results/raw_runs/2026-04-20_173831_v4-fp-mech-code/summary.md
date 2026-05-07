# Benchmark Run: 2026-04-20_173831_v4-fp-mech-code

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-20_173831_v4-fp-mech-code` |
| Date / Time | 2026-04-20 17:38:31 |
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
| `humaneval_has_close_elements` | ACP | 1.00 | 17.8 | 2.2 | 2.2 | 7365 | 10.4 |
| `humaneval_has_close_elements` | MCP | 1.00 | 1.8 | 0.8 | — | 906 | 2.2 |
| `humaneval_derivative` | ACP | 1.00 | 19.4 | 2.6 | 2.6 | 8004 | 10.2 |
| `humaneval_derivative` | MCP | 1.00 | 1.6 | 0.6 | — | 821 | 1.9 |
| `humaneval_fib4` | ACP | 1.00 | 17.8 | 2.2 | 2.2 | 9420 | 11.3 |
| `humaneval_fib4` | MCP | 1.00 | 2.0 | 1.0 | — | 1476 | 3.7 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `humaneval_has_close_elements` | 7365 | 906 | 0.1× |
| `humaneval_derivative` | 8004 | 821 | 0.1× |
| `humaneval_fib4` | 9420 | 1476 | 0.2× |
| **Mean** | **8263** | **1068** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### humaneval_has_close_elements / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 6785 | 8.8 |
| 2 | PASS | ×1 | 17 | 2 | 6811 | 11.0 |
| 3 | PASS | ×1 | 17 | 2 | 6779 | 8.8 |
| 4 | PASS | ×1 | 21 | 3 | 9083 | 11.1 |
| 5 | PASS | ×1 | 17 | 2 | 7367 | 12.2 |

### humaneval_has_close_elements / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 2 | 1 | 1013 | 2.8 |
| 2 | PASS | ×1 | 2 | 1 | 1016 | 2.3 |
| 3 | PASS | ×1 | 1 | 0 | 472 | 1.0 |
| 4 | PASS | ×1 | 2 | 1 | 1016 | 2.7 |
| 5 | PASS | ×1 | 2 | 1 | 1013 | 2.1 |

### humaneval_derivative / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 8651 | 10.5 |
| 2 | PASS | ×1 | 17 | 2 | 6695 | 9.2 |
| 3 | PASS | ×1 | 17 | 2 | 6832 | 9.9 |
| 4 | PASS | ×1 | 21 | 3 | 9187 | 10.6 |
| 5 | PASS | ×1 | 21 | 3 | 8656 | 10.6 |

### humaneval_derivative / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 488 | 1.2 |
| 2 | PASS | ×1 | 2 | 1 | 979 | 1.9 |
| 3 | PASS | ×1 | 2 | 1 | 1169 | 3.4 |
| 4 | PASS | ×1 | 2 | 1 | 979 | 1.7 |
| 5 | PASS | ×1 | 1 | 0 | 488 | 1.1 |

### humaneval_fib4 / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 8770 | 10.2 |
| 2 | PASS | ×1 | 17 | 2 | 8845 | 12.3 |
| 3 | PASS | ×1 | 17 | 2 | 8842 | 11.8 |
| 4 | PASS | ×1 | 17 | 2 | 8807 | 10.1 |
| 5 | PASS | ×1 | 21 | 3 | 11838 | 12.0 |

### humaneval_fib4 / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 2 | 1 | 1420 | 3.4 |
| 2 | PASS | ×1 | 2 | 1 | 1494 | 3.7 |
| 3 | PASS | ×1 | 2 | 1 | 1532 | 4.1 |
| 4 | PASS | ×1 | 2 | 1 | 1420 | 3.9 |
| 5 | PASS | ×1 | 2 | 1 | 1516 | 3.6 |

