# Benchmark Run: 2026-04-12_002939_v2-baseline-hard

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-12_002939_v2-baseline-hard` |
| Date / Time | 2026-04-12 00:29:39 |
| Label | v2-baseline-hard |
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
| Scenarios | `humaneval_fib4`, `humaneval_derivative`, `humaneval_circular_shift`, `spider_employee_manager`, `spider_department_budget`, `spider_product_popularity` |

## Task Completion Rate (TCR) — Overall

| Scenario | ACP TCR | MCP TCR | Δ (ACP − MCP) | Winner |
|---|---|---|---|---|
| `humaneval_fib4` | 1.00 | 1.00 | +0.00 | Tied |
| `humaneval_derivative` | 1.00 | 1.00 | +0.00 | Tied |
| `humaneval_circular_shift` | 1.00 | 1.00 | +0.00 | Tied |
| `spider_employee_manager` | 1.00 | 1.00 | +0.00 | Tied |
| `spider_department_budget` | 1.00 | 1.00 | +0.00 | Tied |
| `spider_product_popularity` | 1.00 | 1.00 | +0.00 | Tied |
| **Mean** | **1.00** | **1.00** | **+0.00** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `humaneval_fib4` | ACP | 3 | 0 | 3 | — | 1.00 |
| `humaneval_fib4` | MCP | 3 | 0 | 3 | — | 1.00 |
| `humaneval_derivative` | ACP | 3 | 0 | 3 | — | 1.00 |
| `humaneval_derivative` | MCP | 3 | 0 | 3 | — | 1.00 |
| `humaneval_circular_shift` | ACP | 3 | 0 | 3 | — | 1.00 |
| `humaneval_circular_shift` | MCP | 3 | 0 | 3 | — | 1.00 |
| `spider_employee_manager` | ACP | 3 | 0 | 3 | — | 1.00 |
| `spider_employee_manager` | MCP | 3 | 0 | 3 | — | 1.00 |
| `spider_department_budget` | ACP | 3 | 0 | 3 | — | 1.00 |
| `spider_department_budget` | MCP | 3 | 0 | 3 | — | 1.00 |
| `spider_product_popularity` | ACP | 3 | 0 | 3 | — | 1.00 |
| `spider_product_popularity` | MCP | 3 | 0 | 3 | — | 1.00 |

## Confusion Matrix

**TP** = committed + oracle passed  **FP** = committed + oracle failed (wrong answer committed — critical MCP risk)  **FN** = aborted + oracle would pass last output (Strictness Tax)  **TN** = aborted + oracle also fails (correct abort)

| Scenario | Protocol | TP | FP | FN | TN | Precision | Recall | FP Rate |
|---|---|---|---|---|---|---|---|---|
| `humaneval_fib4` | ACP | 3 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_fib4` | MCP | 3 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_derivative` | ACP | 3 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_derivative` | MCP | 3 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_circular_shift` | ACP | 3 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_circular_shift` | MCP | 3 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_employee_manager` | ACP | 3 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_employee_manager` | MCP | 3 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_department_budget` | ACP | 3 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_department_budget` | MCP | 3 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_product_popularity` | ACP | 3 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_product_popularity` | MCP | 3 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `humaneval_fib4` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 8815 | 10.3 |
| `humaneval_fib4` | MCP | 1.00 | 1.0 | 0.0 | — | 709 | 1.5 |
| `humaneval_derivative` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 6684 | 8.0 |
| `humaneval_derivative` | MCP | 1.00 | 1.0 | 0.0 | — | 488 | 1.0 |
| `humaneval_circular_shift` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 7471 | 9.1 |
| `humaneval_circular_shift` | MCP | 1.00 | 1.0 | 0.0 | — | 757 | 2.2 |
| `spider_employee_manager` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 5964 | 7.4 |
| `spider_employee_manager` | MCP | 1.00 | 1.0 | 0.0 | — | 404 | 0.8 |
| `spider_department_budget` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 5963 | 7.7 |
| `spider_department_budget` | MCP | 1.00 | 1.0 | 0.0 | — | 367 | 0.9 |
| `spider_product_popularity` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 6547 | 8.3 |
| `spider_product_popularity` | MCP | 1.00 | 1.0 | 0.0 | — | 391 | 0.8 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `humaneval_fib4` | 8815 | 709 | 0.1× |
| `humaneval_derivative` | 6684 | 488 | 0.1× |
| `humaneval_circular_shift` | 7471 | 757 | 0.1× |
| `spider_employee_manager` | 5964 | 404 | 0.1× |
| `spider_department_budget` | 5963 | 367 | 0.1× |
| `spider_product_popularity` | 6547 | 391 | 0.1× |
| **Mean** | **6907** | **519** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### humaneval_fib4 / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 8812 | 10.7 |
| 2 | PASS | — | 17 | 2 | 8827 | 10.3 |
| 3 | PASS | — | 17 | 2 | 8807 | 10.0 |

### humaneval_fib4 / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 791 | 1.8 |
| 2 | PASS | — | 1 | 0 | 668 | 1.3 |
| 3 | PASS | — | 1 | 0 | 669 | 1.4 |

### humaneval_derivative / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 6699 | 7.3 |
| 2 | PASS | — | 17 | 2 | 6701 | 8.2 |
| 3 | PASS | — | 17 | 2 | 6652 | 8.5 |

### humaneval_derivative / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 488 | 1.1 |
| 2 | PASS | — | 1 | 0 | 488 | 0.9 |
| 3 | PASS | — | 1 | 0 | 488 | 1.1 |

### humaneval_circular_shift / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 7457 | 9.7 |
| 2 | PASS | — | 17 | 2 | 7441 | 8.8 |
| 3 | PASS | — | 17 | 2 | 7514 | 9.0 |

### humaneval_circular_shift / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 536 | 1.3 |
| 2 | PASS | — | 1 | 0 | 1200 | 4.2 |
| 3 | PASS | — | 1 | 0 | 536 | 1.2 |

### spider_employee_manager / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 5932 | 7.7 |
| 2 | PASS | — | 17 | 2 | 5950 | 7.3 |
| 3 | PASS | — | 17 | 2 | 6011 | 7.3 |

### spider_employee_manager / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 405 | 0.8 |
| 2 | PASS | — | 1 | 0 | 403 | 0.8 |
| 3 | PASS | — | 1 | 0 | 403 | 1.0 |

### spider_department_budget / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 5963 | 7.4 |
| 2 | PASS | — | 17 | 2 | 5965 | 8.4 |
| 3 | PASS | — | 17 | 2 | 5961 | 7.4 |

### spider_department_budget / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 367 | 0.8 |
| 2 | PASS | — | 1 | 0 | 367 | 1.1 |
| 3 | PASS | — | 1 | 0 | 367 | 0.9 |

### spider_product_popularity / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 6517 | 8.0 |
| 2 | PASS | — | 17 | 2 | 6480 | 8.6 |
| 3 | PASS | — | 17 | 2 | 6644 | 8.3 |

### spider_product_popularity / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 391 | 0.7 |
| 2 | PASS | — | 1 | 0 | 391 | 0.7 |
| 3 | PASS | — | 1 | 0 | 391 | 0.8 |

