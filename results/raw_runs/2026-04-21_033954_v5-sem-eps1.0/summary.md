# Benchmark Run: 2026-04-21_033954_v5-sem-eps1.0

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-21_033954_v5-sem-eps1.0` |
| Date / Time | 2026-04-21 03:39:54 |
| Label | v5-sem-eps1.0 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 10 |
| Noise rate (ε) | 1.0 |
| Noise seed base | 42 (seed = base + trial_index) |
| ACP max retries | 3 |
| ACP max negotiation rounds | 3 |
| MCP max retries | 3 |
| MCP helper agent | True |
| MCP rule repair | True |
| Noise model | per_session |
| Scenarios | `humaneval_has_close_elements`, `humaneval_sort_third`, `spider_concert_hall`, `spider_student_advisor`, `toolbench_weather_pipeline`, `humaneval_fib4`, `humaneval_derivative`, `humaneval_circular_shift`, `spider_employee_manager`, `spider_department_budget`, `spider_product_popularity` |

## Task Completion Rate (TCR) — Overall

| Scenario | ACP TCR | MCP TCR | Δ (ACP − MCP) | Winner |
|---|---|---|---|---|
| `humaneval_has_close_elements` | 1.00 | 0.00 | +1.00 | **ACP** |
| `humaneval_sort_third` | 0.50 | 0.00 | +0.50 | **ACP** |
| `spider_concert_hall` | 0.00 | 0.00 | +0.00 | Tied |
| `spider_student_advisor` | 0.00 | 0.00 | +0.00 | Tied |
| `toolbench_weather_pipeline` | 0.00 | 0.00 | +0.00 | Tied |
| `humaneval_fib4` | 0.00 | 0.00 | +0.00 | Tied |
| `humaneval_derivative` | 0.00 | 0.00 | +0.00 | Tied |
| `humaneval_circular_shift` | 0.00 | 0.00 | +0.00 | Tied |
| `spider_employee_manager` | 0.00 | 0.00 | +0.00 | Tied |
| `spider_department_budget` | 0.00 | 0.00 | +0.00 | Tied |
| `spider_product_popularity` | 0.00 | 0.00 | +0.00 | Tied |
| **Mean** | **0.14** | **0.00** | **+0.14** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 10 | 10 | 0 | 1.00 | — |
| `humaneval_has_close_elements` | MCP | 10 | 10 | 0 | 1.00 | — |
| `humaneval_sort_third` | ACP | 10 | 6 | 4 | 0.83 | 0.00 |
| `humaneval_sort_third` | MCP | 10 | 0 | 10 | — | — |
| `spider_concert_hall` | ACP | 10 | 0 | 10 | — | 0.00 |
| `spider_concert_hall` | MCP | 10 | 0 | 10 | — | — |
| `spider_student_advisor` | ACP | 10 | 0 | 10 | — | 0.00 |
| `spider_student_advisor` | MCP | 10 | 0 | 10 | — | — |
| `toolbench_weather_pipeline` | ACP | 10 | 0 | 10 | — | 0.00 |
| `toolbench_weather_pipeline` | MCP | 10 | 0 | 10 | — | — |
| `humaneval_fib4` | ACP | 10 | 0 | 10 | — | 0.00 |
| `humaneval_fib4` | MCP | 10 | 0 | 10 | — | — |
| `humaneval_derivative` | ACP | 10 | 0 | 10 | — | 0.00 |
| `humaneval_derivative` | MCP | 10 | 0 | 10 | — | — |
| `humaneval_circular_shift` | ACP | 10 | 0 | 10 | — | 0.00 |
| `humaneval_circular_shift` | MCP | 10 | 0 | 10 | — | — |
| `spider_employee_manager` | ACP | 10 | 0 | 10 | — | 0.00 |
| `spider_employee_manager` | MCP | 10 | 0 | 10 | — | — |
| `spider_department_budget` | ACP | 10 | 0 | 10 | — | 0.00 |
| `spider_department_budget` | MCP | 10 | 0 | 10 | — | — |
| `spider_product_popularity` | ACP | 10 | 0 | 10 | — | 0.00 |
| `spider_product_popularity` | MCP | 10 | 0 | 10 | — | — |

## Confusion Matrix

**TP** = committed + oracle passed  **FP** = committed + oracle failed (wrong answer committed — critical MCP risk)  **FN** = aborted + oracle would pass last output (Strictness Tax)  **TN** = aborted + oracle also fails (correct abort)

| Scenario | Protocol | TP | FP | FN | TN | Precision | Recall | FP Rate |
|---|---|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_has_close_elements` | MCP | 0 | 10 | 0 | 0 | 0.00 | — | 1.00 |
| `humaneval_sort_third` | ACP | 5 | 0 | 1 | 4 | 1.00 | 0.83 | 0.00 |
| `humaneval_sort_third` | MCP | 0 | 0 | 0 | 0 | — | — | 0.00 |
| `spider_concert_hall` | ACP | 0 | 0 | 0 | 10 | — | — | 0.00 |
| `spider_concert_hall` | MCP | 0 | 0 | 0 | 0 | — | — | 0.00 |
| `spider_student_advisor` | ACP | 0 | 0 | 0 | 10 | — | — | 0.00 |
| `spider_student_advisor` | MCP | 0 | 0 | 0 | 0 | — | — | 0.00 |
| `toolbench_weather_pipeline` | ACP | 0 | 0 | 0 | 10 | — | — | 0.00 |
| `toolbench_weather_pipeline` | MCP | 0 | 0 | 0 | 0 | — | — | 0.00 |
| `humaneval_fib4` | ACP | 0 | 0 | 0 | 10 | — | — | 0.00 |
| `humaneval_fib4` | MCP | 0 | 0 | 0 | 0 | — | — | 0.00 |
| `humaneval_derivative` | ACP | 0 | 0 | 0 | 10 | — | — | 0.00 |
| `humaneval_derivative` | MCP | 0 | 0 | 0 | 0 | — | — | 0.00 |
| `humaneval_circular_shift` | ACP | 0 | 0 | 0 | 10 | — | — | 0.00 |
| `humaneval_circular_shift` | MCP | 0 | 0 | 0 | 0 | — | — | 0.00 |
| `spider_employee_manager` | ACP | 0 | 0 | 0 | 10 | — | — | 0.00 |
| `spider_employee_manager` | MCP | 0 | 0 | 0 | 0 | — | — | 0.00 |
| `spider_department_budget` | ACP | 0 | 0 | 0 | 10 | — | — | 0.00 |
| `spider_department_budget` | MCP | 0 | 0 | 0 | 0 | — | — | 0.00 |
| `spider_product_popularity` | ACP | 0 | 0 | 0 | 10 | — | — | 0.00 |
| `spider_product_popularity` | MCP | 0 | 0 | 0 | 0 | — | — | 0.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 1.00 | 21.0 | 3.0 | 3.0 | 8955 | 11.1 |
| `humaneval_has_close_elements` | MCP | 0.00 | 1.0 | 0.0 | — | 472 | 1.2 |
| `humaneval_sort_third` | ACP | 0.50 | 12.7 | 1.8 | 1.8 | 5849 | 7.7 |
| `humaneval_sort_third` | MCP | 0.00 | 0.0 | 0.0 | — | 0 | 0.0 |
| `spider_concert_hall` | ACP | 0.00 | 1.0 | 0.0 | 0.0 | 0 | 0.2 |
| `spider_concert_hall` | MCP | 0.00 | 0.0 | 0.0 | — | 0 | 0.0 |
| `spider_student_advisor` | ACP | 0.00 | 1.0 | 0.0 | 0.0 | 0 | 0.1 |
| `spider_student_advisor` | MCP | 0.00 | 0.0 | 0.0 | — | 0 | 0.0 |
| `toolbench_weather_pipeline` | ACP | 0.00 | 1.0 | 0.0 | 0.0 | 0 | 0.2 |
| `toolbench_weather_pipeline` | MCP | 0.00 | 0.0 | 0.0 | — | 0 | 0.0 |
| `humaneval_fib4` | ACP | 0.00 | 1.0 | 0.0 | 0.0 | 0 | 0.2 |
| `humaneval_fib4` | MCP | 0.00 | 0.0 | 0.0 | — | 0 | 0.0 |
| `humaneval_derivative` | ACP | 0.00 | 1.0 | 0.0 | 0.0 | 0 | 0.1 |
| `humaneval_derivative` | MCP | 0.00 | 0.0 | 0.0 | — | 0 | 0.0 |
| `humaneval_circular_shift` | ACP | 0.00 | 1.0 | 0.0 | 0.0 | 0 | 0.1 |
| `humaneval_circular_shift` | MCP | 0.00 | 0.0 | 0.0 | — | 0 | 0.0 |
| `spider_employee_manager` | ACP | 0.00 | 1.0 | 0.0 | 0.0 | 0 | 0.1 |
| `spider_employee_manager` | MCP | 0.00 | 0.0 | 0.0 | — | 0 | 0.0 |
| `spider_department_budget` | ACP | 0.00 | 1.0 | 0.0 | 0.0 | 0 | 0.1 |
| `spider_department_budget` | MCP | 0.00 | 0.0 | 0.0 | — | 0 | 0.0 |
| `spider_product_popularity` | ACP | 0.00 | 1.0 | 0.0 | 0.0 | 0 | 0.1 |
| `spider_product_popularity` | MCP | 0.00 | 0.0 | 0.0 | — | 0 | 0.0 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `humaneval_has_close_elements` | 8955 | 472 | 0.1× |
| `humaneval_sort_third` | 5849 | 0 | 0.0× |
| `spider_concert_hall` | 0 | 0 | nan× |
| `spider_student_advisor` | 0 | 0 | nan× |
| `toolbench_weather_pipeline` | 0 | 0 | nan× |
| `humaneval_fib4` | 0 | 0 | nan× |
| `humaneval_derivative` | 0 | 0 | nan× |
| `humaneval_circular_shift` | 0 | 0 | nan× |
| `spider_employee_manager` | 0 | 0 | nan× |
| `spider_department_budget` | 0 | 0 | nan× |
| `spider_product_popularity` | 0 | 0 | nan× |
| **Mean** | **1346** | **43** | **0.0×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### humaneval_has_close_elements / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 8879 | 9.9 |
| 2 | PASS | ×1 | 21 | 3 | 8863 | 10.6 |
| 3 | PASS | ×1 | 21 | 3 | 9510 | 11.3 |
| 4 | PASS | ×1 | 21 | 3 | 9382 | 16.7 |
| 5 | PASS | ×1 | 21 | 3 | 8871 | 10.5 |
| 6 | PASS | ×1 | 21 | 3 | 8820 | 10.5 |
| 7 | PASS | ×1 | 21 | 3 | 8806 | 10.2 |
| 8 | PASS | ×1 | 21 | 3 | 8786 | 10.8 |
| 9 | PASS | ×1 | 21 | 3 | 8823 | 9.4 |
| 10 | PASS | ×1 | 21 | 3 | 8806 | 10.8 |

### humaneval_has_close_elements / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 472 | 1.1 |
| 2 | PASS | ×1 | 1 | 0 | 472 | 1.2 |
| 3 | PASS | ×1 | 1 | 0 | 472 | 1.2 |
| 4 | PASS | ×1 | 1 | 0 | 472 | 1.0 |
| 5 | PASS | ×1 | 1 | 0 | 472 | 1.0 |
| 6 | PASS | ×1 | 1 | 0 | 472 | 1.1 |
| 7 | PASS | ×1 | 1 | 0 | 472 | 1.3 |
| 8 | PASS | ×1 | 1 | 0 | 472 | 1.1 |
| 9 | PASS | ×1 | 1 | 0 | 472 | 1.4 |
| 10 | PASS | ×1 | 1 | 0 | 472 | 1.3 |

### humaneval_sort_third / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 10311 | 11.5 |
| 2 | PASS | ×1 | 21 | 3 | 10667 | 13.6 |
| 3 | PASS | ×1 | 21 | 3 | 10175 | 11.2 |
| 4 | PASS | ×1 | 21 | 3 | 9914 | 12.7 |
| 5 | PASS | ×1 | 21 | 3 | 9902 | 12.1 |
| 6 | FAIL | ×1 | 18 | 3 | 7524 | 13.3 |
| 7 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 8 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 9 | FAIL | — | 1 | 0 | 0 | 2.2 |
| 10 | FAIL | — | 1 | 0 | 0 | 0.1 |

### spider_concert_hall / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 1 | 0 | 0 | 0.6 |
| 2 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 3 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 4 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 5 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 6 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 7 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 8 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 9 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 10 | FAIL | — | 1 | 0 | 0 | 0.1 |

### spider_student_advisor / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 2 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 3 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 4 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 5 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 6 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 7 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 8 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 9 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 10 | FAIL | — | 1 | 0 | 0 | 0.1 |

### toolbench_weather_pipeline / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 2 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 3 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 4 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 5 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 6 | FAIL | — | 1 | 0 | 0 | 0.3 |
| 7 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 8 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 9 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 10 | FAIL | — | 1 | 0 | 0 | 0.1 |

### humaneval_fib4 / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 2 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 3 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 4 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 5 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 6 | FAIL | — | 1 | 0 | 0 | 0.5 |
| 7 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 8 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 9 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 10 | FAIL | — | 1 | 0 | 0 | 0.2 |

### humaneval_derivative / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 2 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 3 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 4 | FAIL | — | 1 | 0 | 0 | 0.4 |
| 5 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 6 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 7 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 8 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 9 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 10 | FAIL | — | 1 | 0 | 0 | 0.1 |

### humaneval_circular_shift / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 2 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 3 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 4 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 5 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 6 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 7 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 8 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 9 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 10 | FAIL | — | 1 | 0 | 0 | 0.2 |

### spider_employee_manager / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 2 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 3 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 4 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 5 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 6 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 7 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 8 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 9 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 10 | FAIL | — | 1 | 0 | 0 | 0.1 |

### spider_department_budget / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 2 | FAIL | — | 1 | 0 | 0 | 0.4 |
| 3 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 4 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 5 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 6 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 7 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 8 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 9 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 10 | FAIL | — | 1 | 0 | 0 | 0.1 |

### spider_product_popularity / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 2 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 3 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 4 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 5 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 6 | FAIL | — | 1 | 0 | 0 | 0.2 |
| 7 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 8 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 9 | FAIL | — | 1 | 0 | 0 | 0.1 |
| 10 | FAIL | — | 1 | 0 | 0 | 0.1 |

## Failures

**humaneval_has_close_elements / MCP**
- trial 1: ORACLE_FAIL [noise×1]
- trial 2: ORACLE_FAIL [noise×1]
- trial 3: ORACLE_FAIL [noise×1]
- trial 4: ORACLE_FAIL [noise×1]
- trial 5: ORACLE_FAIL [noise×1]
- trial 6: ORACLE_FAIL [noise×1]
- trial 7: ORACLE_FAIL [noise×1]
- trial 8: ORACLE_FAIL [noise×1]
- trial 9: ORACLE_FAIL [noise×1]
- trial 10: ORACLE_FAIL [noise×1]

**humaneval_sort_third / ACP**
- trial 6: EXCEPTION [noise×1] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 7: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 8: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 9: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 10: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er

**humaneval_sort_third / MCP**
- trial 1: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYMn5Prsejgy81P5W85'}
- trial 2: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYMned5rBgWRz7fdxho'}
- trial 3: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYMoC7nYjNDAP7Vd835'}
- trial 4: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYMofe5PhUSthQ2trn7'}
- trial 5: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYMpC95Apu6KpP6nJTR'}
- trial 6: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYMpeB9RTtGxgdefSpv'}
- trial 7: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYMq5xydZzeRiBsB4sa'}
- trial 8: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYMqhgR8D9wNZQvqUf5'}
- trial 9: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYMrKtFgqNV9dAAZyWD'}
- trial 10: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYMrnfZG8sQ8vES9K9h'}

**spider_concert_hall / ACP**
- trial 1: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 2: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 3: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 4: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 5: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 6: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 7: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 8: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 9: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 10: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er

**spider_concert_hall / MCP**
- trial 1: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYN15EYyYwPycC4cbip'}
- trial 2: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYN1akAZFECSP1jucLY'}
- trial 3: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYN232nFWuVteUsbwpq'}
- trial 4: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYN2Vp9sTbipAXvoiBE'}
- trial 5: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYN2q9kgQHdEuFnPSFP'}
- trial 6: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYN3FxL5KFwHXgyKf2i'}
- trial 7: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYN3gkQQrB7EPf3gLq2'}
- trial 8: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYN47YajAgZe1dW9PdU'}
- trial 9: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYN4mF4FJvpxrrEzHU9'}
- trial 10: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYN6WfCm93hMdyGddFC'}

**spider_student_advisor / ACP**
- trial 1: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 2: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 3: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 4: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 5: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 6: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 7: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 8: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 9: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 10: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er

**spider_student_advisor / MCP**
- trial 1: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNCgz3F63VjsvdL3nd'}
- trial 2: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNDCzLVW8mWwKeNbad'}
- trial 3: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNDh1WGTE6CAjJqP4r'}
- trial 4: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNEEW2WpTwhaKUG88w'}
- trial 5: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNEgYBrbGykNkx9U9H'}
- trial 6: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNF8KzJ7X1k2UtTXgc'}
- trial 7: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNFiYqUr1doB7q7ttz'}
- trial 8: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNGHXf9UrtFSrfPaRQ'}
- trial 9: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNGgbURAEJCceDMk5k'}
- trial 10: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNHBraXoB2arGHqQoh'}

**toolbench_weather_pipeline / ACP**
- trial 1: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 2: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 3: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 4: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 5: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 6: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 7: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 8: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 9: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 10: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er

**toolbench_weather_pipeline / MCP**
- trial 1: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNRpWjduDRJqi7PGm8'}
- trial 2: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNSfcnTAFdLZnCKmSw'}
- trial 3: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNT8Q1NEX5TKMEPQGN'}
- trial 4: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNTjcCRyRugZyMW4eK'}
- trial 5: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNXJRS2XiPsiTJn7gY'}
- trial 6: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNXogSACeVXR17XoXR'}
- trial 7: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNYDz386Pxkje15kpq'}
- trial 8: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNYfXbNMgKurjY2FdA'}
- trial 9: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNZHUmfgxjk3xYoMJj'}
- trial 10: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNZoEqaMCs77W3MQ9Y'}

**humaneval_fib4 / ACP**
- trial 1: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 2: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 3: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 4: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 5: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 6: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 7: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 8: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 9: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 10: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er

**humaneval_fib4 / MCP**
- trial 1: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNigHERj19JngNEufb'}
- trial 2: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNjDmoLPotaLeHKvUw'}
- trial 3: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNjqjDMTreFD4xFZdf'}
- trial 4: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNkFYHyRpt9BCpiRC3'}
- trial 5: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNkhaJKs5NptjY7Mq2'}
- trial 6: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNmAMS7U1BQAN3nYcd'}
- trial 7: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNmfNL4FzrDcF7Zzkw'}
- trial 8: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNnKJfE3HPkYd2bKmD'}
- trial 9: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNnj7kUko9jwrR78a5'}
- trial 10: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNoDdNGtzERLSTnrA7'}

**humaneval_derivative / ACP**
- trial 1: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 2: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 3: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 4: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 5: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 6: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 7: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 8: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 9: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 10: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er

**humaneval_derivative / MCP**
- trial 1: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNvsWCF6dKCTh6pt6q'}
- trial 2: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNwTyczogKdFJTWws4'}
- trial 3: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNwrYCepeHTsztqnkE'}
- trial 4: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNxTWRHFCCqtWYGQe2'}
- trial 5: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNyE98goAzU5kBjK3E'}
- trial 6: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNz9xG7fogBvocjcTL'}
- trial 7: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYNzbVHhYsgLniDt1fQ'}
- trial 8: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYP1vNH1ZxGgChKVzrL'}
- trial 9: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYP2bYi6FdxG4LGmL78'}
- trial 10: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYP37oCu2fQ8qi1zzRw'}

**humaneval_circular_shift / ACP**
- trial 1: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 2: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 3: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 4: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 5: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 6: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 7: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 8: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 9: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 10: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er

**humaneval_circular_shift / MCP**
- trial 1: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYP9LbqDfqTEnf3Wjjo'}
- trial 2: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYP9meWiubcqUpxiHF2'}
- trial 3: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPA9DrjgznX2hm4EuE'}
- trial 4: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPAcVrAZNRqdBYEHUH'}
- trial 5: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPBCDoEhLQpAYeQKBm'}
- trial 6: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPBjidZb3oP6LxHg7C'}
- trial 7: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPChktWx6GR7TFS9MR'}
- trial 8: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPD6pdZQFk4oUYB45C'}
- trial 9: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPDYMyRSKFS1MDb3QJ'}
- trial 10: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPDxQoqPMBj5DK4wcN'}

**spider_employee_manager / ACP**
- trial 1: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 2: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 3: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 4: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 5: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 6: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 7: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 8: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 9: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 10: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er

**spider_employee_manager / MCP**
- trial 1: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPLdkYWmyQQ9C7N6hW'}
- trial 2: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPMAFk7imGVVKe8kZL'}
- trial 3: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPMpSfybj5joL9AJvV'}
- trial 4: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPNUskzrP7J51vrhTQ'}
- trial 5: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPPY8HPRMXiybm9Jw4'}
- trial 6: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPR8sAV9v97W5J2jxq'}
- trial 7: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPRZusWMqv7pi4TJGK'}
- trial 8: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPRxyfhSpuGvnAeEis'}
- trial 9: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPSUEtfqyZHKjZMfgg'}
- trial 10: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPTCtT4is6XLzMHBc1'}

**spider_department_budget / ACP**
- trial 1: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 2: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 3: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 4: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 5: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 6: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 7: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 8: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 9: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 10: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er

**spider_department_budget / MCP**
- trial 1: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPavjK2jFvRBQ3nr6v'}
- trial 2: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPbPGLe9hgQYTbFFrh'}
- trial 3: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPbw16t2SCmHw2rLHc'}
- trial 4: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPcXE4U4ELd4rDSzeP'}
- trial 5: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPcxGg6LwczReXFth2'}
- trial 6: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPdYjn7KGMdLaXxCqP'}
- trial 7: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPeBSdyckQFhpo9QLw'}
- trial 8: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPgSNVrPQMYMiym7me'}
- trial 9: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPhGELTuYZhvTw3CZF'}
- trial 10: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPi18RbfH7utYH4DUo'}

**spider_product_popularity / ACP**
- trial 1: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 2: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 3: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 4: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 5: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 6: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 7: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 8: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 9: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er
- trial 10: EXCEPTION [no noise] — Anthropic API billing error — add credits at console.anthropic.com. Original: Er

**spider_product_popularity / MCP**
- trial 1: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPq4nWvUzbf5NRCmcj'}
- trial 2: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPqc2m7txwvgArmY7T'}
- trial 3: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPr25kv3srvwD8iDvR'}
- trial 4: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPrfXMsjy2Cmtmc6yZ'}
- trial 5: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPsEkh7QaTnkiQ8kct'}
- trial 6: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPtgpdPDLnkMr92Qye'}
- trial 7: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPuDpHQFdVqR1Fi5nT'}
- trial 8: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPugbY8FTsmAkRKodT'}
- trial 9: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPvCbfczPwNdNoBGfs'}
- trial 10: exception — Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CaGYPvf8ihNoc5JUCXKLT'}

