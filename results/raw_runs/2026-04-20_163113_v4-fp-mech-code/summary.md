# Benchmark Run: 2026-04-20_163113_v4-fp-mech-code

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-20_163113_v4-fp-mech-code` |
| Date / Time | 2026-04-20 16:31:13 |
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
| `humaneval_has_close_elements` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 6894 | 9.3 |
| `humaneval_has_close_elements` | MCP | 1.00 | 1.4 | 0.4 | — | 688 | 1.9 |
| `humaneval_derivative` | ACP | 1.00 | 18.6 | 2.4 | 2.4 | 7774 | 10.1 |
| `humaneval_derivative` | MCP | 1.00 | 2.0 | 1.0 | — | 1016 | 2.7 |
| `humaneval_fib4` | ACP | 1.00 | 18.6 | 2.4 | 2.4 | 9936 | 11.2 |
| `humaneval_fib4` | MCP | 1.00 | 1.6 | 0.6 | — | 1187 | 2.9 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `humaneval_has_close_elements` | 6894 | 688 | 0.1× |
| `humaneval_derivative` | 7774 | 1016 | 0.1× |
| `humaneval_fib4` | 9936 | 1187 | 0.1× |
| **Mean** | **8201** | **964** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### humaneval_has_close_elements / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 6804 | 8.3 |
| 2 | PASS | ×1 | 17 | 2 | 6837 | 9.7 |
| 3 | PASS | ×1 | 17 | 2 | 7288 | 10.4 |
| 4 | PASS | ×1 | 17 | 2 | 6778 | 9.0 |
| 5 | PASS | ×1 | 17 | 2 | 6765 | 9.2 |

### humaneval_has_close_elements / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 2 | 1 | 1013 | 2.4 |
| 2 | PASS | ×1 | 1 | 0 | 472 | 2.1 |
| 3 | PASS | ×1 | 1 | 0 | 472 | 1.2 |
| 4 | PASS | ×1 | 2 | 1 | 1013 | 2.6 |
| 5 | PASS | ×1 | 1 | 0 | 472 | 1.0 |

### humaneval_derivative / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 8721 | 10.4 |
| 2 | PASS | ×1 | 17 | 2 | 6776 | 9.2 |
| 3 | PASS | ×1 | 21 | 3 | 9169 | 9.9 |
| 4 | PASS | ×1 | 17 | 2 | 6897 | 9.8 |
| 5 | PASS | ×1 | 17 | 2 | 7306 | 11.3 |

### humaneval_derivative / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 2 | 1 | 979 | 2.0 |
| 2 | PASS | ×1 | 2 | 1 | 1169 | 3.9 |
| 3 | PASS | ×1 | 2 | 1 | 979 | 2.2 |
| 4 | PASS | ×1 | 2 | 1 | 979 | 3.5 |
| 5 | PASS | ×1 | 2 | 1 | 976 | 1.7 |

### humaneval_fib4 / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 11838 | 11.5 |
| 2 | PASS | ×1 | 17 | 2 | 8815 | 10.6 |
| 3 | PASS | ×1 | 17 | 2 | 8817 | 10.8 |
| 4 | PASS | ×1 | 21 | 3 | 11604 | 12.3 |
| 5 | PASS | ×1 | 17 | 2 | 8605 | 11.0 |

### humaneval_fib4 / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 2 | 1 | 1533 | 4.2 |
| 2 | PASS | ×1 | 1 | 0 | 651 | 1.4 |
| 3 | PASS | ×1 | 1 | 0 | 707 | 1.9 |
| 4 | PASS | ×1 | 2 | 1 | 1533 | 3.4 |
| 5 | PASS | ×1 | 2 | 1 | 1509 | 3.4 |

