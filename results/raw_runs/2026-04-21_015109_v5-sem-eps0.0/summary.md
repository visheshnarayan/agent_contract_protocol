# Benchmark Run: 2026-04-21_015109_v5-sem-eps0.0

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-21_015109_v5-sem-eps0.0` |
| Date / Time | 2026-04-21 01:51:09 |
| Label | v5-sem-eps0.0 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 10 |
| Noise rate (ε) | 0.0 |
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
| `humaneval_has_close_elements` | 1.00 | 1.00 | +0.00 | Tied |
| `humaneval_sort_third` | 1.00 | 1.00 | +0.00 | Tied |
| `spider_concert_hall` | 1.00 | 1.00 | +0.00 | Tied |
| `spider_student_advisor` | 1.00 | 1.00 | +0.00 | Tied |
| `toolbench_weather_pipeline` | 1.00 | 1.00 | +0.00 | Tied |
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
| `humaneval_has_close_elements` | ACP | 10 | 0 | 10 | — | 1.00 |
| `humaneval_has_close_elements` | MCP | 10 | 0 | 10 | — | 1.00 |
| `humaneval_sort_third` | ACP | 10 | 0 | 10 | — | 1.00 |
| `humaneval_sort_third` | MCP | 10 | 0 | 10 | — | 1.00 |
| `spider_concert_hall` | ACP | 10 | 0 | 10 | — | 1.00 |
| `spider_concert_hall` | MCP | 10 | 0 | 10 | — | 1.00 |
| `spider_student_advisor` | ACP | 10 | 0 | 10 | — | 1.00 |
| `spider_student_advisor` | MCP | 10 | 0 | 10 | — | 1.00 |
| `toolbench_weather_pipeline` | ACP | 10 | 0 | 10 | — | 1.00 |
| `toolbench_weather_pipeline` | MCP | 10 | 0 | 10 | — | 1.00 |
| `humaneval_fib4` | ACP | 10 | 0 | 10 | — | 1.00 |
| `humaneval_fib4` | MCP | 10 | 0 | 10 | — | 1.00 |
| `humaneval_derivative` | ACP | 10 | 0 | 10 | — | 1.00 |
| `humaneval_derivative` | MCP | 10 | 0 | 10 | — | 1.00 |
| `humaneval_circular_shift` | ACP | 10 | 0 | 10 | — | 1.00 |
| `humaneval_circular_shift` | MCP | 10 | 0 | 10 | — | 1.00 |
| `spider_employee_manager` | ACP | 10 | 0 | 10 | — | 1.00 |
| `spider_employee_manager` | MCP | 10 | 0 | 10 | — | 1.00 |
| `spider_department_budget` | ACP | 10 | 0 | 10 | — | 1.00 |
| `spider_department_budget` | MCP | 10 | 0 | 10 | — | 1.00 |
| `spider_product_popularity` | ACP | 10 | 0 | 10 | — | 1.00 |
| `spider_product_popularity` | MCP | 10 | 0 | 10 | — | 1.00 |

## Confusion Matrix

**TP** = committed + oracle passed  **FP** = committed + oracle failed (wrong answer committed — critical MCP risk)  **FN** = aborted + oracle would pass last output (Strictness Tax)  **TN** = aborted + oracle also fails (correct abort)

| Scenario | Protocol | TP | FP | FN | TN | Precision | Recall | FP Rate |
|---|---|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_has_close_elements` | MCP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_sort_third` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_sort_third` | MCP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_concert_hall` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_concert_hall` | MCP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_student_advisor` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_student_advisor` | MCP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `toolbench_weather_pipeline` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `toolbench_weather_pipeline` | MCP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_fib4` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_fib4` | MCP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_derivative` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_derivative` | MCP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_circular_shift` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_circular_shift` | MCP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_employee_manager` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_employee_manager` | MCP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_department_budget` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_department_budget` | MCP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_product_popularity` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_product_popularity` | MCP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 6941 | 8.4 |
| `humaneval_has_close_elements` | MCP | 1.00 | 1.0 | 0.0 | — | 472 | 1.4 |
| `humaneval_sort_third` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 7504 | 9.4 |
| `humaneval_sort_third` | MCP | 1.00 | 1.0 | 0.0 | — | 564 | 1.5 |
| `spider_concert_hall` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 6310 | 9.1 |
| `spider_concert_hall` | MCP | 1.00 | 1.0 | 0.0 | — | 399 | 1.1 |
| `spider_student_advisor` | ACP | 1.00 | 16.6 | 1.9 | 1.9 | 5518 | 9.2 |
| `spider_student_advisor` | MCP | 1.00 | 1.0 | 0.0 | — | 341 | 1.0 |
| `toolbench_weather_pipeline` | ACP | 1.00 | 14.2 | 1.3 | 1.3 | 6362 | 9.2 |
| `toolbench_weather_pipeline` | MCP | 1.00 | 1.0 | 0.0 | — | 548 | 1.2 |
| `humaneval_fib4` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 8823 | 11.3 |
| `humaneval_fib4` | MCP | 1.00 | 1.0 | 0.0 | — | 694 | 1.9 |
| `humaneval_derivative` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 6841 | 9.8 |
| `humaneval_derivative` | MCP | 1.00 | 1.0 | 0.0 | — | 499 | 1.2 |
| `humaneval_circular_shift` | ACP | 1.00 | 17.4 | 2.0 | 2.1 | 7929 | 12.8 |
| `humaneval_circular_shift` | MCP | 1.00 | 1.0 | 0.0 | — | 817 | 2.6 |
| `spider_employee_manager` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 6010 | 8.4 |
| `spider_employee_manager` | MCP | 1.00 | 1.0 | 0.0 | — | 404 | 0.9 |
| `spider_department_budget` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 5949 | 8.7 |
| `spider_department_budget` | MCP | 1.00 | 1.0 | 0.0 | — | 367 | 1.0 |
| `spider_product_popularity` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 6426 | 10.0 |
| `spider_product_popularity` | MCP | 1.00 | 1.0 | 0.0 | — | 391 | 1.0 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `humaneval_has_close_elements` | 6941 | 472 | 0.1× |
| `humaneval_sort_third` | 7504 | 564 | 0.1× |
| `spider_concert_hall` | 6310 | 399 | 0.1× |
| `spider_student_advisor` | 5518 | 341 | 0.1× |
| `toolbench_weather_pipeline` | 6362 | 548 | 0.1× |
| `humaneval_fib4` | 8823 | 694 | 0.1× |
| `humaneval_derivative` | 6841 | 499 | 0.1× |
| `humaneval_circular_shift` | 7929 | 817 | 0.1× |
| `spider_employee_manager` | 6010 | 404 | 0.1× |
| `spider_department_budget` | 5949 | 367 | 0.1× |
| `spider_product_popularity` | 6426 | 391 | 0.1× |
| **Mean** | **6783** | **500** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### humaneval_has_close_elements / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 6778 | 7.9 |
| 2 | PASS | — | 17 | 2 | 6751 | 9.4 |
| 3 | PASS | — | 17 | 2 | 7398 | 8.8 |
| 4 | PASS | — | 17 | 2 | 7141 | 9.4 |
| 5 | PASS | — | 17 | 2 | 6814 | 8.3 |
| 6 | PASS | — | 17 | 2 | 6797 | 8.1 |
| 7 | PASS | — | 17 | 2 | 7371 | 9.2 |
| 8 | PASS | — | 17 | 2 | 6760 | 7.4 |
| 9 | PASS | — | 17 | 2 | 6800 | 8.6 |
| 10 | PASS | — | 17 | 2 | 6801 | 7.3 |

### humaneval_has_close_elements / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 472 | 0.9 |
| 2 | PASS | — | 1 | 0 | 472 | 1.1 |
| 3 | PASS | — | 1 | 0 | 472 | 3.2 |
| 4 | PASS | — | 1 | 0 | 472 | 1.6 |
| 5 | PASS | — | 1 | 0 | 472 | 1.0 |
| 6 | PASS | — | 1 | 0 | 472 | 1.8 |
| 7 | PASS | — | 1 | 0 | 472 | 1.6 |
| 8 | PASS | — | 1 | 0 | 472 | 0.9 |
| 9 | PASS | — | 1 | 0 | 472 | 0.9 |
| 10 | PASS | — | 1 | 0 | 472 | 1.2 |

### humaneval_sort_third / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 7524 | 9.3 |
| 2 | PASS | — | 17 | 2 | 7548 | 8.9 |
| 3 | PASS | — | 17 | 2 | 7294 | 9.5 |
| 4 | PASS | — | 17 | 2 | 7528 | 9.3 |
| 5 | PASS | — | 17 | 2 | 7164 | 9.3 |
| 6 | PASS | — | 17 | 2 | 7617 | 9.2 |
| 7 | PASS | — | 17 | 2 | 7855 | 10.6 |
| 8 | PASS | — | 17 | 2 | 7726 | 11.3 |
| 9 | PASS | — | 17 | 2 | 7645 | 8.6 |
| 10 | PASS | — | 17 | 2 | 7142 | 8.1 |

### humaneval_sort_third / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 550 | 1.4 |
| 2 | PASS | — | 1 | 0 | 566 | 1.5 |
| 3 | PASS | — | 1 | 0 | 569 | 1.4 |
| 4 | PASS | — | 1 | 0 | 566 | 1.7 |
| 5 | PASS | — | 1 | 0 | 566 | 1.5 |
| 6 | PASS | — | 1 | 0 | 567 | 1.4 |
| 7 | PASS | — | 1 | 0 | 577 | 2.0 |
| 8 | PASS | — | 1 | 0 | 569 | 1.4 |
| 9 | PASS | — | 1 | 0 | 566 | 1.6 |
| 10 | PASS | — | 1 | 0 | 548 | 1.5 |

### spider_concert_hall / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 6222 | 10.2 |
| 2 | PASS | — | 17 | 2 | 6373 | 8.1 |
| 3 | PASS | — | 17 | 2 | 6258 | 8.0 |
| 4 | PASS | — | 17 | 2 | 6292 | 8.0 |
| 5 | PASS | — | 17 | 2 | 6288 | 9.7 |
| 6 | PASS | — | 17 | 2 | 6223 | 9.9 |
| 7 | PASS | — | 17 | 2 | 6388 | 8.0 |
| 8 | PASS | — | 17 | 2 | 6429 | 9.6 |
| 9 | PASS | — | 17 | 2 | 6388 | 10.2 |
| 10 | PASS | — | 17 | 2 | 6241 | 9.3 |

### spider_concert_hall / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 399 | 1.1 |
| 2 | PASS | — | 1 | 0 | 399 | 1.0 |
| 3 | PASS | — | 1 | 0 | 399 | 1.1 |
| 4 | PASS | — | 1 | 0 | 399 | 1.0 |
| 5 | PASS | — | 1 | 0 | 399 | 1.1 |
| 6 | PASS | — | 1 | 0 | 399 | 1.2 |
| 7 | PASS | — | 1 | 0 | 399 | 1.1 |
| 8 | PASS | — | 1 | 0 | 399 | 1.1 |
| 9 | PASS | — | 1 | 0 | 399 | 1.6 |
| 10 | PASS | — | 1 | 0 | 399 | 0.8 |

### spider_student_advisor / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 5533 | 8.4 |
| 2 | PASS | — | 13 | 1 | 4322 | 7.5 |
| 3 | PASS | — | 17 | 2 | 5601 | 7.0 |
| 4 | PASS | — | 17 | 2 | 5708 | 8.3 |
| 5 | PASS | — | 17 | 2 | 5753 | 8.5 |
| 6 | PASS | — | 17 | 2 | 5771 | 17.6 |
| 7 | PASS | — | 17 | 2 | 5647 | 7.9 |
| 8 | PASS | — | 17 | 2 | 5597 | 7.9 |
| 9 | PASS | — | 17 | 2 | 5660 | 10.4 |
| 10 | PASS | — | 17 | 2 | 5584 | 8.6 |

### spider_student_advisor / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 341 | 0.6 |
| 2 | PASS | — | 1 | 0 | 341 | 1.0 |
| 3 | PASS | — | 1 | 0 | 341 | 0.7 |
| 4 | PASS | — | 1 | 0 | 341 | 0.8 |
| 5 | PASS | — | 1 | 0 | 341 | 0.6 |
| 6 | PASS | — | 1 | 0 | 341 | 1.2 |
| 7 | PASS | — | 1 | 0 | 341 | 1.7 |
| 8 | PASS | — | 1 | 0 | 341 | 1.4 |
| 9 | PASS | — | 1 | 0 | 341 | 1.0 |
| 10 | PASS | — | 1 | 0 | 341 | 0.7 |

### toolbench_weather_pipeline / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 7765 | 10.0 |
| 2 | PASS | — | 13 | 1 | 5789 | 8.5 |
| 3 | PASS | — | 17 | 2 | 7737 | 9.6 |
| 4 | PASS | — | 13 | 1 | 5691 | 10.4 |
| 5 | PASS | — | 13 | 1 | 5913 | 9.4 |
| 6 | PASS | — | 17 | 2 | 7423 | 9.5 |
| 7 | PASS | — | 13 | 1 | 5788 | 9.0 |
| 8 | PASS | — | 13 | 1 | 5915 | 8.9 |
| 9 | PASS | — | 13 | 1 | 5804 | 8.9 |
| 10 | PASS | — | 13 | 1 | 5793 | 8.2 |

### toolbench_weather_pipeline / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 547 | 1.3 |
| 2 | PASS | — | 1 | 0 | 547 | 1.0 |
| 3 | PASS | — | 1 | 0 | 547 | 1.4 |
| 4 | PASS | — | 1 | 0 | 547 | 1.0 |
| 5 | PASS | — | 1 | 0 | 547 | 1.0 |
| 6 | PASS | — | 1 | 0 | 547 | 1.2 |
| 7 | PASS | — | 1 | 0 | 555 | 1.5 |
| 8 | PASS | — | 1 | 0 | 547 | 1.2 |
| 9 | PASS | — | 1 | 0 | 547 | 1.4 |
| 10 | PASS | — | 1 | 0 | 547 | 1.2 |

### humaneval_fib4 / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 8821 | 12.0 |
| 2 | PASS | — | 17 | 2 | 8885 | 11.8 |
| 3 | PASS | — | 17 | 2 | 8844 | 9.8 |
| 4 | PASS | — | 17 | 2 | 8958 | 16.4 |
| 5 | PASS | — | 17 | 2 | 8917 | 12.9 |
| 6 | PASS | — | 17 | 2 | 8703 | 9.4 |
| 7 | PASS | — | 17 | 2 | 8703 | 10.5 |
| 8 | PASS | — | 17 | 2 | 8789 | 9.7 |
| 9 | PASS | — | 17 | 2 | 8799 | 9.4 |
| 10 | PASS | — | 17 | 2 | 8815 | 11.1 |

### humaneval_fib4 / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 669 | 2.5 |
| 2 | PASS | — | 1 | 0 | 707 | 1.9 |
| 3 | PASS | — | 1 | 0 | 696 | 1.7 |
| 4 | PASS | — | 1 | 0 | 651 | 1.5 |
| 5 | PASS | — | 1 | 0 | 707 | 1.8 |
| 6 | PASS | — | 1 | 0 | 721 | 1.8 |
| 7 | PASS | — | 1 | 0 | 796 | 1.9 |
| 8 | PASS | — | 1 | 0 | 669 | 2.5 |
| 9 | PASS | — | 1 | 0 | 669 | 2.3 |
| 10 | PASS | — | 1 | 0 | 651 | 1.5 |

### humaneval_derivative / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 6826 | 9.0 |
| 2 | PASS | — | 17 | 2 | 6713 | 10.1 |
| 3 | PASS | — | 17 | 2 | 6750 | 10.1 |
| 4 | PASS | — | 17 | 2 | 6710 | 8.6 |
| 5 | PASS | — | 17 | 2 | 6711 | 13.2 |
| 6 | PASS | — | 17 | 2 | 7128 | 10.7 |
| 7 | PASS | — | 17 | 2 | 6948 | 9.2 |
| 8 | PASS | — | 17 | 2 | 6661 | 8.5 |
| 9 | PASS | — | 17 | 2 | 7264 | 10.0 |
| 10 | PASS | — | 17 | 2 | 6703 | 8.8 |

### humaneval_derivative / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 488 | 1.6 |
| 2 | PASS | — | 1 | 0 | 488 | 0.9 |
| 3 | PASS | — | 1 | 0 | 488 | 0.9 |
| 4 | PASS | — | 1 | 0 | 488 | 1.1 |
| 5 | PASS | — | 1 | 0 | 595 | 1.4 |
| 6 | PASS | — | 1 | 0 | 488 | 1.5 |
| 7 | PASS | — | 1 | 0 | 488 | 1.1 |
| 8 | PASS | — | 1 | 0 | 488 | 1.0 |
| 9 | PASS | — | 1 | 0 | 488 | 1.1 |
| 10 | PASS | — | 1 | 0 | 488 | 1.4 |

### humaneval_circular_shift / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 7399 | 12.2 |
| 2 | PASS | — | 17 | 2 | 7504 | 9.4 |
| 3 | PASS | — | 21 | 2 | 12123 | 20.5 |
| 4 | PASS | — | 17 | 2 | 7511 | 8.8 |
| 5 | PASS | — | 17 | 2 | 7452 | 9.0 |
| 6 | PASS | — | 17 | 2 | 7471 | 21.9 |
| 7 | PASS | — | 17 | 2 | 7387 | 16.8 |
| 8 | PASS | — | 17 | 2 | 7462 | 10.6 |
| 9 | PASS | — | 17 | 2 | 7475 | 9.4 |
| 10 | PASS | — | 17 | 2 | 7506 | 9.4 |

### humaneval_circular_shift / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 1333 | 5.3 |
| 2 | PASS | — | 1 | 0 | 714 | 2.1 |
| 3 | PASS | — | 1 | 0 | 536 | 1.2 |
| 4 | PASS | — | 1 | 0 | 527 | 1.2 |
| 5 | PASS | — | 1 | 0 | 1079 | 3.7 |
| 6 | PASS | — | 1 | 0 | 1214 | 4.2 |
| 7 | PASS | — | 1 | 0 | 536 | 1.2 |
| 8 | PASS | — | 1 | 0 | 536 | 1.2 |
| 9 | PASS | — | 1 | 0 | 536 | 1.1 |
| 10 | PASS | — | 1 | 0 | 1159 | 4.5 |

### spider_employee_manager / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 6078 | 8.5 |
| 2 | PASS | — | 17 | 2 | 6159 | 9.0 |
| 3 | PASS | — | 17 | 2 | 6063 | 8.7 |
| 4 | PASS | — | 17 | 2 | 5910 | 10.0 |
| 5 | PASS | — | 17 | 2 | 5934 | 7.0 |
| 6 | PASS | — | 17 | 2 | 5986 | 8.4 |
| 7 | PASS | — | 17 | 2 | 6067 | 8.0 |
| 8 | PASS | — | 17 | 2 | 5952 | 8.2 |
| 9 | PASS | — | 17 | 2 | 6044 | 7.0 |
| 10 | PASS | — | 17 | 2 | 5906 | 9.2 |

### spider_employee_manager / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 405 | 0.7 |
| 2 | PASS | — | 1 | 0 | 405 | 0.7 |
| 3 | PASS | — | 1 | 0 | 403 | 0.8 |
| 4 | PASS | — | 1 | 0 | 405 | 0.9 |
| 5 | PASS | — | 1 | 0 | 403 | 0.7 |
| 6 | PASS | — | 1 | 0 | 405 | 0.8 |
| 7 | PASS | — | 1 | 0 | 403 | 1.2 |
| 8 | PASS | — | 1 | 0 | 403 | 0.9 |
| 9 | PASS | — | 1 | 0 | 403 | 1.1 |
| 10 | PASS | — | 1 | 0 | 405 | 1.6 |

### spider_department_budget / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 6013 | 8.9 |
| 2 | PASS | — | 17 | 2 | 6015 | 8.6 |
| 3 | PASS | — | 17 | 2 | 5983 | 7.6 |
| 4 | PASS | — | 17 | 2 | 5991 | 8.2 |
| 5 | PASS | — | 17 | 2 | 5869 | 8.4 |
| 6 | PASS | — | 17 | 2 | 5848 | 7.6 |
| 7 | PASS | — | 17 | 2 | 5974 | 8.9 |
| 8 | PASS | — | 17 | 2 | 5872 | 7.5 |
| 9 | PASS | — | 17 | 2 | 5986 | 13.1 |
| 10 | PASS | — | 17 | 2 | 5939 | 8.1 |

### spider_department_budget / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 367 | 0.8 |
| 2 | PASS | — | 1 | 0 | 367 | 2.0 |
| 3 | PASS | — | 1 | 0 | 367 | 1.0 |
| 4 | PASS | — | 1 | 0 | 367 | 1.0 |
| 5 | PASS | — | 1 | 0 | 367 | 0.9 |
| 6 | PASS | — | 1 | 0 | 367 | 0.9 |
| 7 | PASS | — | 1 | 0 | 367 | 0.8 |
| 8 | PASS | — | 1 | 0 | 367 | 1.2 |
| 9 | PASS | — | 1 | 0 | 367 | 0.8 |
| 10 | PASS | — | 1 | 0 | 367 | 1.0 |

### spider_product_popularity / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 6656 | 10.3 |
| 2 | PASS | — | 17 | 2 | 6349 | 17.9 |
| 3 | PASS | — | 17 | 2 | 6267 | 7.9 |
| 4 | PASS | — | 17 | 2 | 6532 | 10.7 |
| 5 | PASS | — | 17 | 2 | 6317 | 7.9 |
| 6 | PASS | — | 17 | 2 | 6473 | 7.8 |
| 7 | PASS | — | 17 | 2 | 6354 | 8.4 |
| 8 | PASS | — | 17 | 2 | 6460 | 8.3 |
| 9 | PASS | — | 17 | 2 | 6299 | 11.1 |
| 10 | PASS | — | 17 | 2 | 6549 | 9.6 |

### spider_product_popularity / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 391 | 1.0 |
| 2 | PASS | — | 1 | 0 | 391 | 1.0 |
| 3 | PASS | — | 1 | 0 | 391 | 1.1 |
| 4 | PASS | — | 1 | 0 | 391 | 0.9 |
| 5 | PASS | — | 1 | 0 | 391 | 0.9 |
| 6 | PASS | — | 1 | 0 | 391 | 0.9 |
| 7 | PASS | — | 1 | 0 | 391 | 1.1 |
| 8 | PASS | — | 1 | 0 | 391 | 0.8 |
| 9 | PASS | — | 1 | 0 | 391 | 0.8 |
| 10 | PASS | — | 1 | 0 | 391 | 1.1 |

