# Benchmark Run: 2026-04-21_014310_v4-fp-mech-code

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-21_014310_v4-fp-mech-code` |
| Date / Time | 2026-04-21 01:43:10 |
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
| `humaneval_has_close_elements` | 1.00 | 0.00 | +1.00 | **ACP** |
| `humaneval_derivative` | 1.00 | 0.00 | +1.00 | **ACP** |
| `humaneval_fib4` | 1.00 | 0.00 | +1.00 | **ACP** |
| **Mean** | **1.00** | **0.00** | **+1.00** | |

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
| `humaneval_has_close_elements` | MCP | 0 | 5 | 0 | 0 | 0.00 | — | 1.00 |
| `humaneval_derivative` | ACP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_derivative` | MCP | 0 | 5 | 0 | 0 | 0.00 | — | 1.00 |
| `humaneval_fib4` | ACP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_fib4` | MCP | 0 | 5 | 0 | 0 | 0.00 | — | 1.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 1.00 | 21.0 | 3.0 | 3.0 | 8948 | 10.3 |
| `humaneval_has_close_elements` | MCP | 0.00 | 1.0 | 0.0 | — | 472 | 1.1 |
| `humaneval_derivative` | ACP | 1.00 | 21.0 | 3.0 | 3.0 | 9028 | 11.3 |
| `humaneval_derivative` | MCP | 0.00 | 1.0 | 0.0 | — | 488 | 1.4 |
| `humaneval_fib4` | ACP | 1.00 | 21.0 | 3.0 | 3.0 | 11451 | 11.4 |
| `humaneval_fib4` | MCP | 0.00 | 1.0 | 0.0 | — | 700 | 1.8 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `humaneval_has_close_elements` | 8948 | 472 | 0.1× |
| `humaneval_derivative` | 9028 | 488 | 0.1× |
| `humaneval_fib4` | 11451 | 700 | 0.1× |
| **Mean** | **9809** | **553** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### humaneval_has_close_elements / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 8813 | 10.4 |
| 2 | PASS | ×1 | 21 | 3 | 8808 | 9.6 |
| 3 | PASS | ×1 | 21 | 3 | 8797 | 8.5 |
| 4 | PASS | ×1 | 21 | 3 | 8733 | 9.5 |
| 5 | PASS | ×1 | 21 | 3 | 9590 | 13.5 |

### humaneval_has_close_elements / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 472 | 1.0 |
| 2 | PASS | ×1 | 1 | 0 | 472 | 1.3 |
| 3 | PASS | ×1 | 1 | 0 | 472 | 1.0 |
| 4 | PASS | ×1 | 1 | 0 | 472 | 1.1 |
| 5 | PASS | ×1 | 1 | 0 | 472 | 1.3 |

### humaneval_derivative / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 8958 | 12.3 |
| 2 | PASS | ×1 | 21 | 3 | 8991 | 10.6 |
| 3 | PASS | ×1 | 21 | 3 | 8928 | 14.3 |
| 4 | PASS | ×1 | 21 | 3 | 9334 | 9.5 |
| 5 | PASS | ×1 | 21 | 3 | 8928 | 10.0 |

### humaneval_derivative / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 488 | 2.4 |
| 2 | PASS | ×1 | 1 | 0 | 488 | 1.1 |
| 3 | PASS | ×1 | 1 | 0 | 488 | 0.9 |
| 4 | PASS | ×1 | 1 | 0 | 488 | 0.9 |
| 5 | PASS | ×1 | 1 | 0 | 488 | 1.7 |

### humaneval_fib4 / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 11526 | 11.6 |
| 2 | PASS | ×1 | 21 | 3 | 11588 | 10.6 |
| 3 | PASS | ×1 | 21 | 3 | 11417 | 10.7 |
| 4 | PASS | ×1 | 21 | 3 | 11537 | 13.5 |
| 5 | PASS | ×1 | 21 | 3 | 11186 | 10.7 |

### humaneval_fib4 / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 707 | 1.8 |
| 2 | PASS | ×1 | 1 | 0 | 707 | 1.7 |
| 3 | PASS | ×1 | 1 | 0 | 669 | 1.4 |
| 4 | PASS | ×1 | 1 | 0 | 710 | 2.3 |
| 5 | PASS | ×1 | 1 | 0 | 707 | 1.8 |

## Failures

**humaneval_has_close_elements / MCP**
- trial 1: ORACLE_FAIL [noise×1]
- trial 2: ORACLE_FAIL [noise×1]
- trial 3: ORACLE_FAIL [noise×1]
- trial 4: ORACLE_FAIL [noise×1]
- trial 5: ORACLE_FAIL [noise×1]

**humaneval_derivative / MCP**
- trial 1: ORACLE_FAIL [noise×1]
- trial 2: ORACLE_FAIL [noise×1]
- trial 3: ORACLE_FAIL [noise×1]
- trial 4: ORACLE_FAIL [noise×1]
- trial 5: ORACLE_FAIL [noise×1]

**humaneval_fib4 / MCP**
- trial 1: ORACLE_FAIL [noise×1]
- trial 2: ORACLE_FAIL [noise×1]
- trial 3: ORACLE_FAIL [noise×1]
- trial 4: ORACLE_FAIL [noise×1]
- trial 5: ORACLE_FAIL [noise×1]

