# Benchmark Run: 2026-04-21_023241_v5-sem-eps0.4

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-21_023241_v5-sem-eps0.4` |
| Date / Time | 2026-04-21 02:32:41 |
| Label | v5-sem-eps0.4 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 10 |
| Noise rate (ε) | 0.4 |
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
| `humaneval_has_close_elements` | 1.00 | 0.70 | +0.30 | **ACP** |
| `humaneval_sort_third` | 1.00 | 0.70 | +0.30 | **ACP** |
| `spider_concert_hall` | 1.00 | 0.40 | +0.60 | **ACP** |
| `spider_student_advisor` | 1.00 | 0.50 | +0.50 | **ACP** |
| `toolbench_weather_pipeline` | 1.00 | 0.90 | +0.10 | **ACP** |
| `humaneval_fib4` | 1.00 | 0.50 | +0.50 | **ACP** |
| `humaneval_derivative` | 1.00 | 0.60 | +0.40 | **ACP** |
| `humaneval_circular_shift` | 1.00 | 0.50 | +0.50 | **ACP** |
| `spider_employee_manager` | 0.90 | 0.40 | +0.50 | **ACP** |
| `spider_department_budget` | 1.00 | 0.40 | +0.60 | **ACP** |
| `spider_product_popularity` | 1.00 | 0.50 | +0.50 | **ACP** |
| **Mean** | **0.99** | **0.55** | **+0.44** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 10 | 6 | 4 | 1.00 | 1.00 |
| `humaneval_has_close_elements` | MCP | 10 | 3 | 7 | 1.00 | 1.00 |
| `humaneval_sort_third` | ACP | 10 | 6 | 4 | 1.00 | 1.00 |
| `humaneval_sort_third` | MCP | 10 | 3 | 7 | 1.00 | 1.00 |
| `spider_concert_hall` | ACP | 10 | 8 | 2 | 1.00 | 1.00 |
| `spider_concert_hall` | MCP | 10 | 6 | 4 | 1.00 | 1.00 |
| `spider_student_advisor` | ACP | 10 | 8 | 2 | 1.00 | 1.00 |
| `spider_student_advisor` | MCP | 10 | 5 | 5 | 1.00 | 1.00 |
| `toolbench_weather_pipeline` | ACP | 10 | 5 | 5 | 1.00 | 1.00 |
| `toolbench_weather_pipeline` | MCP | 10 | 1 | 9 | 1.00 | 1.00 |
| `humaneval_fib4` | ACP | 10 | 7 | 3 | 1.00 | 1.00 |
| `humaneval_fib4` | MCP | 10 | 5 | 5 | 1.00 | 1.00 |
| `humaneval_derivative` | ACP | 10 | 7 | 3 | 1.00 | 1.00 |
| `humaneval_derivative` | MCP | 10 | 4 | 6 | 1.00 | 1.00 |
| `humaneval_circular_shift` | ACP | 10 | 8 | 2 | 1.00 | 1.00 |
| `humaneval_circular_shift` | MCP | 10 | 5 | 5 | 1.00 | 1.00 |
| `spider_employee_manager` | ACP | 10 | 9 | 1 | 0.89 | 1.00 |
| `spider_employee_manager` | MCP | 10 | 6 | 4 | 1.00 | 1.00 |
| `spider_department_budget` | ACP | 10 | 8 | 2 | 1.00 | 1.00 |
| `spider_department_budget` | MCP | 10 | 6 | 4 | 1.00 | 1.00 |
| `spider_product_popularity` | ACP | 10 | 9 | 1 | 1.00 | 1.00 |
| `spider_product_popularity` | MCP | 10 | 5 | 5 | 1.00 | 1.00 |

## Confusion Matrix

**TP** = committed + oracle passed  **FP** = committed + oracle failed (wrong answer committed — critical MCP risk)  **FN** = aborted + oracle would pass last output (Strictness Tax)  **TN** = aborted + oracle also fails (correct abort)

| Scenario | Protocol | TP | FP | FN | TN | Precision | Recall | FP Rate |
|---|---|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_has_close_elements` | MCP | 7 | 3 | 0 | 0 | 0.70 | 1.00 | 0.30 |
| `humaneval_sort_third` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_sort_third` | MCP | 7 | 3 | 0 | 0 | 0.70 | 1.00 | 0.30 |
| `spider_concert_hall` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_concert_hall` | MCP | 4 | 6 | 0 | 0 | 0.40 | 1.00 | 0.60 |
| `spider_student_advisor` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_student_advisor` | MCP | 5 | 5 | 0 | 0 | 0.50 | 1.00 | 0.50 |
| `toolbench_weather_pipeline` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `toolbench_weather_pipeline` | MCP | 9 | 1 | 0 | 0 | 0.90 | 1.00 | 0.10 |
| `humaneval_fib4` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_fib4` | MCP | 5 | 5 | 0 | 0 | 0.50 | 1.00 | 0.50 |
| `humaneval_derivative` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_derivative` | MCP | 6 | 4 | 0 | 0 | 0.60 | 1.00 | 0.40 |
| `humaneval_circular_shift` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_circular_shift` | MCP | 5 | 5 | 0 | 0 | 0.50 | 1.00 | 0.50 |
| `spider_employee_manager` | ACP | 9 | 0 | 0 | 1 | 1.00 | 1.00 | 0.00 |
| `spider_employee_manager` | MCP | 4 | 6 | 0 | 0 | 0.40 | 1.00 | 0.60 |
| `spider_department_budget` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_department_budget` | MCP | 4 | 6 | 0 | 0 | 0.40 | 1.00 | 0.60 |
| `spider_product_popularity` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_product_popularity` | MCP | 5 | 5 | 0 | 0 | 0.50 | 1.00 | 0.50 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 1.00 | 19.4 | 2.6 | 2.6 | 8099 | 10.2 |
| `humaneval_has_close_elements` | MCP | 0.70 | 1.0 | 0.0 | — | 472 | 1.1 |
| `humaneval_sort_third` | ACP | 1.00 | 19.4 | 2.6 | 2.6 | 9163 | 11.7 |
| `humaneval_sort_third` | MCP | 0.70 | 1.0 | 0.0 | — | 568 | 1.8 |
| `spider_concert_hall` | ACP | 1.00 | 19.4 | 2.6 | 2.6 | 7323 | 10.7 |
| `spider_concert_hall` | MCP | 0.40 | 1.0 | 0.0 | — | 399 | 1.6 |
| `spider_student_advisor` | ACP | 1.00 | 17.8 | 2.2 | 2.2 | 5936 | 8.5 |
| `spider_student_advisor` | MCP | 0.50 | 1.0 | 0.0 | — | 341 | 1.0 |
| `toolbench_weather_pipeline` | ACP | 1.00 | 15.8 | 1.7 | 1.7 | 7050 | 10.0 |
| `toolbench_weather_pipeline` | MCP | 0.90 | 1.0 | 0.0 | — | 547 | 1.2 |
| `humaneval_fib4` | ACP | 1.00 | 19.0 | 2.5 | 2.5 | 10123 | 11.7 |
| `humaneval_fib4` | MCP | 0.50 | 1.0 | 0.0 | — | 688 | 1.9 |
| `humaneval_derivative` | ACP | 1.00 | 19.0 | 2.5 | 2.5 | 8058 | 10.2 |
| `humaneval_derivative` | MCP | 0.60 | 1.0 | 0.0 | — | 499 | 1.4 |
| `humaneval_circular_shift` | ACP | 1.00 | 20.2 | 2.8 | 2.8 | 9278 | 11.8 |
| `humaneval_circular_shift` | MCP | 0.50 | 1.0 | 0.0 | — | 813 | 2.9 |
| `spider_employee_manager` | ACP | 0.90 | 18.2 | 2.4 | 2.4 | 6458 | 9.0 |
| `spider_employee_manager` | MCP | 0.40 | 1.0 | 0.0 | — | 403 | 1.2 |
| `spider_department_budget` | ACP | 1.00 | 19.4 | 2.6 | 2.6 | 7027 | 9.7 |
| `spider_department_budget` | MCP | 0.40 | 1.0 | 0.0 | — | 367 | 1.1 |
| `spider_product_popularity` | ACP | 1.00 | 18.6 | 2.4 | 2.4 | 7025 | 10.2 |
| `spider_product_popularity` | MCP | 0.50 | 1.0 | 0.0 | — | 391 | 1.1 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `humaneval_has_close_elements` | 8099 | 472 | 0.1× |
| `humaneval_sort_third` | 9163 | 568 | 0.1× |
| `spider_concert_hall` | 7323 | 399 | 0.1× |
| `spider_student_advisor` | 5936 | 341 | 0.1× |
| `toolbench_weather_pipeline` | 7050 | 547 | 0.1× |
| `humaneval_fib4` | 10123 | 688 | 0.1× |
| `humaneval_derivative` | 8058 | 499 | 0.1× |
| `humaneval_circular_shift` | 9278 | 813 | 0.1× |
| `spider_employee_manager` | 6458 | 403 | 0.1× |
| `spider_department_budget` | 7027 | 367 | 0.1× |
| `spider_product_popularity` | 7025 | 391 | 0.1× |
| **Mean** | **7776** | **499** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### humaneval_has_close_elements / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 6787 | 9.0 |
| 2 | PASS | — | 17 | 2 | 6842 | 9.8 |
| 3 | PASS | — | 17 | 2 | 7408 | 9.8 |
| 4 | PASS | — | 17 | 2 | 6797 | 9.0 |
| 5 | PASS | ×1 | 21 | 3 | 8797 | 13.5 |
| 6 | PASS | ×1 | 21 | 3 | 8766 | 8.6 |
| 7 | PASS | ×1 | 21 | 3 | 8942 | 11.6 |
| 8 | PASS | ×1 | 21 | 3 | 8767 | 9.7 |
| 9 | PASS | ×1 | 21 | 3 | 8939 | 10.3 |
| 10 | PASS | ×1 | 21 | 3 | 8949 | 10.1 |

### humaneval_has_close_elements / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 472 | 1.2 |
| 2 | PASS | — | 1 | 0 | 472 | 1.0 |
| 3 | PASS | — | 1 | 0 | 472 | 1.1 |
| 4 | PASS | — | 1 | 0 | 472 | 0.9 |
| 5 | PASS | ×1 | 1 | 0 | 472 | 1.2 |
| 6 | PASS | ×1 | 1 | 0 | 472 | 1.1 |
| 7 | PASS | — | 1 | 0 | 472 | 1.0 |
| 8 | PASS | ×1 | 1 | 0 | 472 | 1.3 |
| 9 | PASS | — | 1 | 0 | 472 | 0.9 |
| 10 | PASS | — | 1 | 0 | 472 | 1.0 |

### humaneval_sort_third / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 9978 | 10.2 |
| 2 | PASS | ×1 | 21 | 3 | 10081 | 13.4 |
| 3 | PASS | — | 17 | 2 | 7412 | 9.7 |
| 4 | PASS | ×1 | 21 | 3 | 10050 | 10.6 |
| 5 | PASS | — | 17 | 2 | 7898 | 11.0 |
| 6 | PASS | ×1 | 21 | 3 | 10439 | 13.8 |
| 7 | PASS | — | 17 | 2 | 7577 | 14.6 |
| 8 | PASS | — | 17 | 2 | 7857 | 9.2 |
| 9 | PASS | ×1 | 21 | 3 | 10046 | 10.1 |
| 10 | PASS | ×1 | 21 | 3 | 10292 | 14.4 |

### humaneval_sort_third / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 566 | 1.6 |
| 2 | PASS | — | 1 | 0 | 566 | 1.6 |
| 3 | PASS | — | 1 | 0 | 576 | 1.5 |
| 4 | PASS | ×1 | 1 | 0 | 569 | 1.7 |
| 5 | PASS | — | 1 | 0 | 569 | 2.1 |
| 6 | PASS | — | 1 | 0 | 566 | 1.6 |
| 7 | PASS | — | 1 | 0 | 569 | 2.3 |
| 8 | PASS | — | 1 | 0 | 566 | 1.5 |
| 9 | PASS | ×1 | 1 | 0 | 566 | 2.0 |
| 10 | PASS | — | 1 | 0 | 566 | 1.8 |

### spider_concert_hall / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 8170 | 9.2 |
| 2 | PASS | ×1 | 21 | 3 | 8007 | 11.3 |
| 3 | PASS | ×1 | 21 | 3 | 8063 | 10.2 |
| 4 | PASS | ×1 | 17 | 2 | 6312 | 8.7 |
| 5 | PASS | — | 17 | 2 | 6189 | 7.4 |
| 6 | PASS | ×1 | 21 | 3 | 8011 | 12.2 |
| 7 | PASS | — | 17 | 2 | 6184 | 11.0 |
| 8 | PASS | ×1 | 21 | 3 | 8144 | 10.6 |
| 9 | PASS | ×1 | 17 | 2 | 6172 | 14.0 |
| 10 | PASS | ×1 | 21 | 3 | 7982 | 11.9 |

### spider_concert_hall / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 399 | 1.2 |
| 2 | PASS | ×1 | 1 | 0 | 399 | 1.4 |
| 3 | PASS | ×1 | 1 | 0 | 399 | 1.1 |
| 4 | PASS | — | 1 | 0 | 399 | 1.4 |
| 5 | PASS | — | 1 | 0 | 399 | 2.4 |
| 6 | PASS | ×1 | 1 | 0 | 399 | 1.2 |
| 7 | PASS | — | 1 | 0 | 399 | 4.1 |
| 8 | PASS | ×1 | 1 | 0 | 399 | 1.2 |
| 9 | PASS | — | 1 | 0 | 399 | 1.0 |
| 10 | PASS | ×1 | 1 | 0 | 399 | 1.1 |

### spider_student_advisor / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 5478 | 7.5 |
| 2 | PASS | ×1 | 17 | 2 | 5539 | 8.0 |
| 3 | PASS | — | 17 | 2 | 5769 | 8.5 |
| 4 | PASS | ×1 | 17 | 2 | 5565 | 7.7 |
| 5 | PASS | ×1 | 21 | 3 | 7173 | 8.8 |
| 6 | PASS | — | 17 | 2 | 5733 | 8.9 |
| 7 | PASS | ×1 | 21 | 3 | 7349 | 10.3 |
| 8 | PASS | ×1 | 17 | 2 | 5539 | 9.2 |
| 9 | PASS | ×1 | 17 | 2 | 5617 | 7.3 |
| 10 | PASS | ×1 | 17 | 2 | 5595 | 8.6 |

### spider_student_advisor / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 341 | 0.9 |
| 2 | PASS | ×1 | 1 | 0 | 341 | 1.1 |
| 3 | PASS | — | 1 | 0 | 341 | 0.8 |
| 4 | PASS | ×1 | 1 | 0 | 341 | 0.9 |
| 5 | PASS | — | 1 | 0 | 341 | 1.0 |
| 6 | PASS | — | 1 | 0 | 341 | 1.0 |
| 7 | PASS | — | 1 | 0 | 341 | 1.1 |
| 8 | PASS | — | 1 | 0 | 341 | 1.0 |
| 9 | PASS | ×1 | 1 | 0 | 341 | 1.2 |
| 10 | PASS | ×1 | 1 | 0 | 341 | 0.8 |

### toolbench_weather_pipeline / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 7516 | 10.6 |
| 2 | PASS | — | 13 | 1 | 5763 | 10.2 |
| 3 | PASS | ×1 | 17 | 2 | 7401 | 9.2 |
| 4 | PASS | — | 13 | 1 | 5866 | 9.4 |
| 5 | PASS | — | 17 | 2 | 7737 | 9.8 |
| 6 | PASS | ×1 | 17 | 2 | 7593 | 10.6 |
| 7 | PASS | ×1 | 17 | 2 | 7439 | 9.8 |
| 8 | PASS | — | 13 | 1 | 5699 | 10.1 |
| 9 | PASS | ×1 | 21 | 3 | 9616 | 11.0 |
| 10 | PASS | — | 13 | 1 | 5868 | 9.1 |

### toolbench_weather_pipeline / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 547 | 1.2 |
| 2 | PASS | — | 1 | 0 | 547 | 1.2 |
| 3 | PASS | — | 1 | 0 | 547 | 1.1 |
| 4 | PASS | — | 1 | 0 | 547 | 1.4 |
| 5 | PASS | — | 1 | 0 | 547 | 1.1 |
| 6 | PASS | — | 1 | 0 | 547 | 1.2 |
| 7 | PASS | — | 1 | 0 | 547 | 1.2 |
| 8 | PASS | — | 1 | 0 | 547 | 1.2 |
| 9 | PASS | ×1 | 1 | 0 | 547 | 1.2 |
| 10 | PASS | — | 1 | 0 | 547 | 1.1 |

### humaneval_fib4 / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 8769 | 10.2 |
| 2 | PASS | ×1 | 21 | 3 | 11536 | 13.0 |
| 3 | PASS | ×1 | 21 | 3 | 11496 | 12.0 |
| 4 | PASS | ×1 | 17 | 2 | 8653 | 9.6 |
| 5 | PASS | ×1 | 17 | 2 | 8730 | 11.3 |
| 6 | PASS | ×1 | 21 | 3 | 11359 | 13.1 |
| 7 | PASS | ×1 | 21 | 3 | 11429 | 13.5 |
| 8 | PASS | — | 17 | 2 | 8877 | 11.2 |
| 9 | PASS | ×1 | 21 | 3 | 11600 | 12.0 |
| 10 | PASS | — | 17 | 2 | 8779 | 11.2 |

### humaneval_fib4 / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 669 | 1.7 |
| 2 | PASS | ×1 | 1 | 0 | 707 | 1.8 |
| 3 | PASS | ×1 | 1 | 0 | 675 | 1.7 |
| 4 | PASS | — | 1 | 0 | 707 | 2.6 |
| 5 | PASS | — | 1 | 0 | 651 | 1.7 |
| 6 | PASS | ×1 | 1 | 0 | 721 | 2.1 |
| 7 | PASS | ×1 | 1 | 0 | 707 | 1.7 |
| 8 | PASS | — | 1 | 0 | 651 | 1.4 |
| 9 | PASS | ×1 | 1 | 0 | 669 | 1.8 |
| 10 | PASS | — | 1 | 0 | 721 | 2.0 |

### humaneval_derivative / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 7418 | 11.8 |
| 2 | PASS | ×1 | 21 | 3 | 8971 | 12.2 |
| 3 | PASS | ×1 | 21 | 3 | 9327 | 10.6 |
| 4 | PASS | — | 17 | 2 | 7223 | 9.0 |
| 5 | PASS | — | 17 | 2 | 6627 | 9.2 |
| 6 | PASS | ×1 | 21 | 3 | 8969 | 9.9 |
| 7 | PASS | ×1 | 21 | 3 | 9033 | 10.6 |
| 8 | PASS | ×1 | 21 | 3 | 9476 | 11.6 |
| 9 | PASS | ×1 | 17 | 2 | 6870 | 9.3 |
| 10 | PASS | — | 17 | 2 | 6665 | 8.3 |

### humaneval_derivative / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 488 | 1.8 |
| 2 | PASS | ×1 | 1 | 0 | 488 | 1.0 |
| 3 | PASS | — | 1 | 0 | 488 | 1.1 |
| 4 | PASS | — | 1 | 0 | 595 | 1.4 |
| 5 | PASS | — | 1 | 0 | 488 | 0.9 |
| 6 | PASS | ×1 | 1 | 0 | 488 | 2.8 |
| 7 | PASS | ×1 | 1 | 0 | 488 | 1.2 |
| 8 | PASS | ×1 | 1 | 0 | 488 | 1.1 |
| 9 | PASS | — | 1 | 0 | 488 | 1.3 |
| 10 | PASS | — | 1 | 0 | 488 | 1.2 |

### humaneval_circular_shift / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 9901 | 11.4 |
| 2 | PASS | ×1 | 21 | 3 | 9958 | 12.3 |
| 3 | PASS | ×1 | 21 | 3 | 9865 | 15.0 |
| 4 | PASS | ×1 | 21 | 3 | 9757 | 10.0 |
| 5 | PASS | ×1 | 21 | 3 | 9784 | 11.5 |
| 6 | PASS | — | 17 | 2 | 7467 | 12.5 |
| 7 | PASS | ×1 | 21 | 3 | 9730 | 12.4 |
| 8 | PASS | ×1 | 21 | 3 | 9446 | 13.4 |
| 9 | PASS | ×1 | 21 | 3 | 9469 | 9.8 |
| 10 | PASS | — | 17 | 2 | 7404 | 9.9 |

### humaneval_circular_shift / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 1079 | 4.7 |
| 2 | PASS | — | 1 | 0 | 536 | 1.3 |
| 3 | PASS | — | 1 | 0 | 728 | 2.1 |
| 4 | PASS | ×1 | 1 | 0 | 536 | 1.4 |
| 5 | PASS | ×1 | 1 | 0 | 536 | 1.3 |
| 6 | PASS | — | 1 | 0 | 536 | 1.4 |
| 7 | PASS | ×1 | 1 | 0 | 1213 | 4.5 |
| 8 | PASS | ×1 | 1 | 0 | 536 | 1.5 |
| 9 | PASS | ×1 | 1 | 0 | 1218 | 6.0 |
| 10 | PASS | — | 1 | 0 | 1216 | 4.6 |

### spider_employee_manager / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 6151 | 8.4 |
| 2 | PASS | ×1 | 17 | 2 | 5894 | 9.0 |
| 3 | PASS | ×1 | 17 | 2 | 5985 | 9.7 |
| 4 | FAIL | ×1 | 21 | 4 | 7719 | 10.8 |
| 5 | PASS | ×1 | 21 | 3 | 7598 | 12.2 |
| 6 | PASS | ×1 | 17 | 2 | 5894 | 7.3 |
| 7 | PASS | ×1 | 17 | 2 | 5856 | 7.7 |
| 8 | PASS | ×1 | 17 | 2 | 5889 | 7.4 |
| 9 | PASS | ×1 | 21 | 3 | 7669 | 9.6 |
| 10 | PASS | ×1 | 17 | 2 | 5920 | 8.2 |

### spider_employee_manager / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 403 | 1.0 |
| 2 | PASS | ×1 | 1 | 0 | 403 | 1.3 |
| 3 | PASS | ×1 | 1 | 0 | 405 | 0.9 |
| 4 | PASS | — | 1 | 0 | 405 | 1.3 |
| 5 | PASS | ×1 | 1 | 0 | 403 | 2.2 |
| 6 | PASS | ×1 | 1 | 0 | 403 | 1.0 |
| 7 | PASS | — | 1 | 0 | 403 | 1.0 |
| 8 | PASS | ×1 | 1 | 0 | 403 | 0.8 |
| 9 | PASS | — | 1 | 0 | 403 | 0.9 |
| 10 | PASS | ×1 | 1 | 0 | 403 | 1.6 |

### spider_department_budget / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 6014 | 11.2 |
| 2 | PASS | ×1 | 21 | 3 | 7714 | 9.5 |
| 3 | PASS | — | 17 | 2 | 5917 | 7.9 |
| 4 | PASS | ×1 | 21 | 3 | 7739 | 10.9 |
| 5 | PASS | ×1 | 21 | 3 | 7757 | 9.6 |
| 6 | PASS | ×1 | 17 | 2 | 5881 | 7.7 |
| 7 | PASS | ×1 | 21 | 3 | 7848 | 11.6 |
| 8 | PASS | — | 17 | 2 | 5894 | 8.7 |
| 9 | PASS | ×1 | 21 | 3 | 7779 | 9.8 |
| 10 | PASS | ×1 | 21 | 3 | 7726 | 10.3 |

### spider_department_budget / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 367 | 1.0 |
| 2 | PASS | ×1 | 1 | 0 | 367 | 1.0 |
| 3 | PASS | — | 1 | 0 | 367 | 1.3 |
| 4 | PASS | ×1 | 1 | 0 | 367 | 1.0 |
| 5 | PASS | ×1 | 1 | 0 | 367 | 0.9 |
| 6 | PASS | — | 1 | 0 | 367 | 1.2 |
| 7 | PASS | ×1 | 1 | 0 | 367 | 1.3 |
| 8 | PASS | — | 1 | 0 | 367 | 1.1 |
| 9 | PASS | ×1 | 1 | 0 | 367 | 0.9 |
| 10 | PASS | ×1 | 1 | 0 | 367 | 1.0 |

### spider_product_popularity / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 8001 | 9.5 |
| 2 | PASS | ×1 | 17 | 2 | 6183 | 8.9 |
| 3 | PASS | ×1 | 17 | 2 | 6131 | 9.9 |
| 4 | PASS | — | 17 | 2 | 6283 | 8.4 |
| 5 | PASS | ×1 | 21 | 3 | 8238 | 11.6 |
| 6 | PASS | ×1 | 17 | 2 | 6237 | 9.0 |
| 7 | PASS | ×1 | 17 | 2 | 6351 | 9.8 |
| 8 | PASS | ×1 | 17 | 2 | 6541 | 10.4 |
| 9 | PASS | ×1 | 21 | 3 | 8060 | 9.9 |
| 10 | PASS | ×1 | 21 | 3 | 8221 | 14.3 |

### spider_product_popularity / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 391 | 0.8 |
| 2 | PASS | — | 1 | 0 | 391 | 0.8 |
| 3 | PASS | — | 1 | 0 | 391 | 0.9 |
| 4 | PASS | — | 1 | 0 | 391 | 1.8 |
| 5 | PASS | ×1 | 1 | 0 | 391 | 1.0 |
| 6 | PASS | — | 1 | 0 | 391 | 1.0 |
| 7 | PASS | ×1 | 1 | 0 | 391 | 1.1 |
| 8 | PASS | — | 1 | 0 | 391 | 1.1 |
| 9 | PASS | ×1 | 1 | 0 | 391 | 1.0 |
| 10 | PASS | ×1 | 1 | 0 | 391 | 1.6 |

## Failures

**humaneval_has_close_elements / MCP**
- trial 5: ORACLE_FAIL [noise×1]
- trial 6: ORACLE_FAIL [noise×1]
- trial 8: ORACLE_FAIL [noise×1]

**humaneval_sort_third / MCP**
- trial 1: ORACLE_FAIL [noise×1]
- trial 4: ORACLE_FAIL [noise×1]
- trial 9: ORACLE_FAIL [noise×1]

**spider_concert_hall / MCP**
- trial 1: ORACLE_FAIL [noise×1]
- trial 2: ORACLE_FAIL [noise×1]
- trial 3: ORACLE_FAIL [noise×1]
- trial 6: ORACLE_FAIL [noise×1]
- trial 8: ORACLE_FAIL [noise×1]
- trial 10: ORACLE_FAIL [noise×1]

**spider_student_advisor / MCP**
- trial 1: ORACLE_FAIL [noise×1]
- trial 2: ORACLE_FAIL [noise×1]
- trial 4: ORACLE_FAIL [noise×1]
- trial 9: ORACLE_FAIL [noise×1]
- trial 10: ORACLE_FAIL [noise×1]

**toolbench_weather_pipeline / MCP**
- trial 9: ORACLE_FAIL [noise×1]

**humaneval_fib4 / MCP**
- trial 2: ORACLE_FAIL [noise×1]
- trial 3: ORACLE_FAIL [noise×1]
- trial 6: ORACLE_FAIL [noise×1]
- trial 7: ORACLE_FAIL [noise×1]
- trial 9: ORACLE_FAIL [noise×1]

**humaneval_derivative / MCP**
- trial 2: ORACLE_FAIL [noise×1]
- trial 6: ORACLE_FAIL [noise×1]
- trial 7: ORACLE_FAIL [noise×1]
- trial 8: ORACLE_FAIL [noise×1]

**humaneval_circular_shift / MCP**
- trial 4: ORACLE_FAIL [noise×1]
- trial 5: ORACLE_FAIL [noise×1]
- trial 7: ORACLE_FAIL [noise×1]
- trial 8: ORACLE_FAIL [noise×1]
- trial 9: ORACLE_FAIL [noise×1]

**spider_employee_manager / ACP**
- trial 4: ABORTED [noise×1]

**spider_employee_manager / MCP**
- trial 2: ORACLE_FAIL [noise×1]
- trial 3: ORACLE_FAIL [noise×1]
- trial 5: ORACLE_FAIL [noise×1]
- trial 6: ORACLE_FAIL [noise×1]
- trial 8: ORACLE_FAIL [noise×1]
- trial 10: ORACLE_FAIL [noise×1]

**spider_department_budget / MCP**
- trial 2: ORACLE_FAIL [noise×1]
- trial 4: ORACLE_FAIL [noise×1]
- trial 5: ORACLE_FAIL [noise×1]
- trial 7: ORACLE_FAIL [noise×1]
- trial 9: ORACLE_FAIL [noise×1]
- trial 10: ORACLE_FAIL [noise×1]

**spider_product_popularity / MCP**
- trial 1: ORACLE_FAIL [noise×1]
- trial 5: ORACLE_FAIL [noise×1]
- trial 7: ORACLE_FAIL [noise×1]
- trial 9: ORACLE_FAIL [noise×1]
- trial 10: ORACLE_FAIL [noise×1]

