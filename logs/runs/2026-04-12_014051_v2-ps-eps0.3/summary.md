# Benchmark Run: 2026-04-12_014051_v2-ps-eps0.3

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-12_014051_v2-ps-eps0.3` |
| Date / Time | 2026-04-12 01:40:51 |
| Label | v2-ps-eps0.3 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 10 |
| Noise rate (ε) | 0.3 |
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
| `toolbench_weather_pipeline` | 0.90 | 1.00 | -0.10 | **MCP** |
| `humaneval_fib4` | 1.00 | 1.00 | +0.00 | Tied |
| `humaneval_derivative` | 1.00 | 1.00 | +0.00 | Tied |
| `humaneval_circular_shift` | 1.00 | 1.00 | +0.00 | Tied |
| `spider_employee_manager` | 1.00 | 1.00 | +0.00 | Tied |
| `spider_department_budget` | 1.00 | 1.00 | +0.00 | Tied |
| `spider_product_popularity` | 1.00 | 1.00 | +0.00 | Tied |
| **Mean** | **0.99** | **1.00** | **-0.01** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 10 | 5 | 5 | 1.00 | 1.00 |
| `humaneval_has_close_elements` | MCP | 10 | 1 | 9 | 1.00 | 1.00 |
| `humaneval_sort_third` | ACP | 10 | 8 | 2 | 1.00 | 1.00 |
| `humaneval_sort_third` | MCP | 10 | 1 | 9 | 1.00 | 1.00 |
| `spider_concert_hall` | ACP | 10 | 8 | 2 | 1.00 | 1.00 |
| `spider_concert_hall` | MCP | 10 | 3 | 7 | 1.00 | 1.00 |
| `spider_student_advisor` | ACP | 10 | 6 | 4 | 1.00 | 1.00 |
| `spider_student_advisor` | MCP | 10 | 2 | 8 | 1.00 | 1.00 |
| `toolbench_weather_pipeline` | ACP | 10 | 4 | 6 | 0.75 | 1.00 |
| `toolbench_weather_pipeline` | MCP | 10 | 1 | 9 | 1.00 | 1.00 |
| `humaneval_fib4` | ACP | 10 | 7 | 3 | 1.00 | 1.00 |
| `humaneval_fib4` | MCP | 10 | 3 | 7 | 1.00 | 1.00 |
| `humaneval_derivative` | ACP | 10 | 8 | 2 | 1.00 | 1.00 |
| `humaneval_derivative` | MCP | 10 | 5 | 5 | 1.00 | 1.00 |
| `humaneval_circular_shift` | ACP | 10 | 7 | 3 | 1.00 | 1.00 |
| `humaneval_circular_shift` | MCP | 10 | 3 | 7 | 1.00 | 1.00 |
| `spider_employee_manager` | ACP | 10 | 5 | 5 | 1.00 | 1.00 |
| `spider_employee_manager` | MCP | 10 | 3 | 7 | 1.00 | 1.00 |
| `spider_department_budget` | ACP | 10 | 6 | 4 | 1.00 | 1.00 |
| `spider_department_budget` | MCP | 10 | 3 | 7 | 1.00 | 1.00 |
| `spider_product_popularity` | ACP | 10 | 6 | 4 | 1.00 | 1.00 |
| `spider_product_popularity` | MCP | 10 | 3 | 7 | 1.00 | 1.00 |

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
| `toolbench_weather_pipeline` | ACP | 9 | 0 | 0 | 1 | 1.00 | 1.00 | 0.00 |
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
| `humaneval_has_close_elements` | ACP | 1.00 | 17.4 | 2.1 | 2.1 | 7228 | 8.4 |
| `humaneval_has_close_elements` | MCP | 1.00 | 1.1 | 0.1 | — | 522 | 1.1 |
| `humaneval_sort_third` | ACP | 1.00 | 18.2 | 2.3 | 2.3 | 8523 | 9.5 |
| `humaneval_sort_third` | MCP | 1.00 | 1.0 | 0.0 | — | 570 | 1.5 |
| `spider_concert_hall` | ACP | 1.00 | 17.4 | 2.1 | 2.1 | 6600 | 9.1 |
| `spider_concert_hall` | MCP | 1.00 | 1.0 | 0.0 | — | 399 | 1.1 |
| `spider_student_advisor` | ACP | 1.00 | 17.4 | 2.1 | 2.1 | 5815 | 7.8 |
| `spider_student_advisor` | MCP | 1.00 | 1.1 | 0.1 | — | 374 | 1.0 |
| `toolbench_weather_pipeline` | ACP | 0.90 | 15.0 | 1.6 | 1.6 | 6732 | 9.3 |
| `toolbench_weather_pipeline` | MCP | 1.00 | 1.1 | 0.1 | — | 601 | 1.3 |
| `humaneval_fib4` | ACP | 1.00 | 17.8 | 2.2 | 2.2 | 9401 | 10.6 |
| `humaneval_fib4` | MCP | 1.00 | 1.3 | 0.3 | — | 866 | 2.2 |
| `humaneval_derivative` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 6840 | 8.9 |
| `humaneval_derivative` | MCP | 1.00 | 1.4 | 0.4 | — | 692 | 1.5 |
| `humaneval_circular_shift` | ACP | 1.00 | 17.4 | 2.1 | 2.1 | 7642 | 9.2 |
| `humaneval_circular_shift` | MCP | 1.00 | 1.1 | 0.1 | — | 999 | 3.3 |
| `spider_employee_manager` | ACP | 1.00 | 17.4 | 2.1 | 2.1 | 6138 | 7.6 |
| `spider_employee_manager` | MCP | 1.00 | 1.2 | 0.2 | — | 478 | 1.1 |
| `spider_department_budget` | ACP | 1.00 | 17.4 | 2.1 | 2.1 | 6062 | 8.1 |
| `spider_department_budget` | MCP | 1.00 | 1.2 | 0.2 | — | 437 | 1.1 |
| `spider_product_popularity` | ACP | 1.00 | 17.4 | 2.1 | 2.1 | 6587 | 8.5 |
| `spider_product_popularity` | MCP | 1.00 | 1.2 | 0.2 | — | 493 | 1.3 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `humaneval_has_close_elements` | 7228 | 522 | 0.1× |
| `humaneval_sort_third` | 8523 | 570 | 0.1× |
| `spider_concert_hall` | 6600 | 399 | 0.1× |
| `spider_student_advisor` | 5815 | 374 | 0.1× |
| `toolbench_weather_pipeline` | 6732 | 601 | 0.1× |
| `humaneval_fib4` | 9401 | 866 | 0.1× |
| `humaneval_derivative` | 6840 | 692 | 0.1× |
| `humaneval_circular_shift` | 7642 | 999 | 0.1× |
| `spider_employee_manager` | 6138 | 478 | 0.1× |
| `spider_department_budget` | 6062 | 437 | 0.1× |
| `spider_product_popularity` | 6587 | 493 | 0.1× |
| **Mean** | **7052** | **585** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### humaneval_has_close_elements / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 6787 | 8.4 |
| 2 | PASS | — | 17 | 2 | 6809 | 7.7 |
| 3 | PASS | — | 17 | 2 | 6747 | 7.2 |
| 4 | PASS | ×1 | 21 | 3 | 10305 | 11.8 |
| 5 | PASS | — | 17 | 2 | 6768 | 7.5 |
| 6 | PASS | ×1 | 17 | 2 | 7277 | 9.3 |
| 7 | PASS | ×1 | 17 | 2 | 6747 | 7.4 |
| 8 | PASS | ×1 | 17 | 2 | 7280 | 8.7 |
| 9 | PASS | — | 17 | 2 | 6779 | 7.2 |
| 10 | PASS | ×1 | 17 | 2 | 6783 | 8.4 |

### humaneval_has_close_elements / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 472 | 0.9 |
| 2 | PASS | — | 1 | 0 | 472 | 1.6 |
| 3 | PASS | — | 1 | 0 | 472 | 1.0 |
| 4 | PASS | — | 1 | 0 | 472 | 1.1 |
| 5 | PASS | — | 1 | 0 | 472 | 1.0 |
| 6 | PASS | — | 1 | 0 | 472 | 1.0 |
| 7 | PASS | — | 1 | 0 | 472 | 0.9 |
| 8 | PASS | ×1 | 2 | 1 | 970 | 1.8 |
| 9 | PASS | — | 1 | 0 | 472 | 1.0 |
| 10 | PASS | — | 1 | 0 | 472 | 1.1 |

### humaneval_sort_third / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 10505 | 10.3 |
| 2 | PASS | ×1 | 17 | 2 | 7814 | 9.2 |
| 3 | PASS | ×1 | 21 | 3 | 10037 | 9.2 |
| 4 | PASS | ×1 | 17 | 2 | 7932 | 9.4 |
| 5 | PASS | ×1 | 17 | 2 | 7405 | 7.9 |
| 6 | PASS | ×1 | 17 | 2 | 7682 | 8.5 |
| 7 | PASS | ×1 | 17 | 2 | 7663 | 8.8 |
| 8 | PASS | — | 17 | 2 | 7903 | 9.9 |
| 9 | PASS | ×1 | 21 | 3 | 10581 | 10.7 |
| 10 | PASS | — | 17 | 2 | 7704 | 11.1 |

### humaneval_sort_third / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 577 | 1.4 |
| 2 | PASS | — | 1 | 0 | 566 | 1.5 |
| 3 | PASS | — | 1 | 0 | 566 | 1.4 |
| 4 | PASS | ×1 | 1 | 0 | 569 | 2.1 |
| 5 | PASS | — | 1 | 0 | 567 | 1.6 |
| 6 | PASS | — | 1 | 0 | 569 | 1.4 |
| 7 | PASS | — | 1 | 0 | 566 | 1.4 |
| 8 | PASS | — | 1 | 0 | 566 | 1.5 |
| 9 | PASS | — | 1 | 0 | 580 | 1.5 |
| 10 | PASS | — | 1 | 0 | 569 | 1.6 |

### spider_concert_hall / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 6248 | 9.1 |
| 2 | PASS | ×1 | 17 | 2 | 6256 | 8.5 |
| 3 | PASS | ×1 | 17 | 2 | 6358 | 7.9 |
| 4 | PASS | — | 17 | 2 | 6233 | 9.6 |
| 5 | PASS | — | 17 | 2 | 6298 | 9.0 |
| 6 | PASS | ×1 | 17 | 2 | 6271 | 7.7 |
| 7 | PASS | ×1 | 17 | 2 | 6279 | 9.0 |
| 8 | PASS | ×1 | 17 | 2 | 6381 | 9.3 |
| 9 | PASS | ×1 | 17 | 2 | 6407 | 8.5 |
| 10 | PASS | ×1 | 21 | 3 | 9271 | 12.3 |

### spider_concert_hall / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 399 | 0.9 |
| 2 | PASS | ×1 | 1 | 0 | 399 | 1.1 |
| 3 | PASS | — | 1 | 0 | 399 | 1.1 |
| 4 | PASS | — | 1 | 0 | 399 | 1.1 |
| 5 | PASS | — | 1 | 0 | 399 | 0.9 |
| 6 | PASS | — | 1 | 0 | 399 | 1.1 |
| 7 | PASS | ×1 | 1 | 0 | 399 | 0.9 |
| 8 | PASS | — | 1 | 0 | 399 | 1.7 |
| 9 | PASS | ×1 | 1 | 0 | 399 | 1.0 |
| 10 | PASS | — | 1 | 0 | 399 | 1.1 |

### spider_student_advisor / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 5711 | 8.9 |
| 2 | PASS | ×1 | 17 | 2 | 5512 | 7.3 |
| 3 | PASS | ×1 | 17 | 2 | 5783 | 7.3 |
| 4 | PASS | ×1 | 17 | 2 | 5672 | 7.2 |
| 5 | PASS | — | 17 | 2 | 5734 | 7.1 |
| 6 | PASS | — | 17 | 2 | 5704 | 7.6 |
| 7 | PASS | ×1 | 21 | 3 | 7346 | 8.3 |
| 8 | PASS | ×1 | 17 | 2 | 5509 | 7.2 |
| 9 | PASS | ×1 | 17 | 2 | 5697 | 10.6 |
| 10 | PASS | — | 17 | 2 | 5479 | 6.5 |

### spider_student_advisor / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 341 | 0.7 |
| 2 | PASS | ×1 | 2 | 1 | 672 | 1.7 |
| 3 | PASS | ×1 | 1 | 0 | 341 | 0.7 |
| 4 | PASS | — | 1 | 0 | 341 | 0.8 |
| 5 | PASS | — | 1 | 0 | 341 | 1.1 |
| 6 | PASS | — | 1 | 0 | 341 | 1.5 |
| 7 | PASS | — | 1 | 0 | 341 | 0.7 |
| 8 | PASS | — | 1 | 0 | 341 | 0.7 |
| 9 | PASS | — | 1 | 0 | 341 | 0.9 |
| 10 | PASS | — | 1 | 0 | 341 | 0.8 |

### toolbench_weather_pipeline / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 13 | 1 | 5767 | 8.7 |
| 2 | PASS | ×1 | 13 | 1 | 5808 | 8.3 |
| 3 | PASS | ×1 | 17 | 2 | 7391 | 9.4 |
| 4 | PASS | — | 13 | 1 | 5799 | 8.8 |
| 5 | PASS | — | 13 | 1 | 5783 | 8.1 |
| 6 | PASS | ×1 | 17 | 2 | 7522 | 9.9 |
| 7 | PASS | — | 13 | 1 | 5870 | 8.7 |
| 8 | PASS | — | 13 | 1 | 5904 | 11.4 |
| 9 | FAIL | ×1 | 21 | 4 | 9956 | 10.2 |
| 10 | PASS | — | 17 | 2 | 7517 | 9.6 |

### toolbench_weather_pipeline / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 547 | 1.1 |
| 2 | PASS | — | 1 | 0 | 547 | 1.1 |
| 3 | PASS | ×1 | 2 | 1 | 1078 | 2.1 |
| 4 | PASS | — | 1 | 0 | 547 | 1.4 |
| 5 | PASS | — | 1 | 0 | 547 | 1.0 |
| 6 | PASS | — | 1 | 0 | 547 | 1.1 |
| 7 | PASS | — | 1 | 0 | 547 | 1.3 |
| 8 | PASS | — | 1 | 0 | 547 | 1.2 |
| 9 | PASS | — | 1 | 0 | 547 | 1.0 |
| 10 | PASS | — | 1 | 0 | 555 | 1.3 |

### humaneval_fib4 / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 8769 | 9.9 |
| 2 | PASS | — | 17 | 2 | 8780 | 9.5 |
| 3 | PASS | ×1 | 21 | 3 | 11532 | 10.6 |
| 4 | PASS | ×1 | 17 | 2 | 8590 | 12.7 |
| 5 | PASS | ×1 | 17 | 2 | 8418 | 11.2 |
| 6 | PASS | ×1 | 21 | 3 | 13387 | 15.2 |
| 7 | PASS | ×1 | 17 | 2 | 8432 | 8.7 |
| 8 | PASS | ×1 | 17 | 2 | 8577 | 8.9 |
| 9 | PASS | ×1 | 17 | 2 | 8754 | 9.8 |
| 10 | PASS | — | 17 | 2 | 8770 | 9.7 |

### humaneval_fib4 / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 687 | 1.6 |
| 2 | PASS | — | 1 | 0 | 669 | 1.5 |
| 3 | PASS | — | 1 | 0 | 687 | 1.7 |
| 4 | PASS | ×1 | 2 | 1 | 1259 | 3.0 |
| 5 | PASS | ×1 | 2 | 1 | 1317 | 4.2 |
| 6 | PASS | — | 1 | 0 | 668 | 1.4 |
| 7 | PASS | ×1 | 2 | 1 | 1266 | 2.7 |
| 8 | PASS | — | 1 | 0 | 707 | 1.7 |
| 9 | PASS | — | 1 | 0 | 696 | 1.7 |
| 10 | PASS | — | 1 | 0 | 707 | 1.9 |

### humaneval_derivative / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 7201 | 9.7 |
| 2 | PASS | — | 17 | 2 | 6759 | 8.6 |
| 3 | PASS | — | 17 | 2 | 6612 | 8.5 |
| 4 | PASS | ×1 | 17 | 2 | 6674 | 8.2 |
| 5 | PASS | ×1 | 17 | 2 | 6665 | 9.2 |
| 6 | PASS | ×1 | 17 | 2 | 7238 | 9.2 |
| 7 | PASS | ×1 | 17 | 2 | 6875 | 9.1 |
| 8 | PASS | ×1 | 17 | 2 | 6853 | 8.1 |
| 9 | PASS | ×1 | 17 | 2 | 6804 | 8.3 |
| 10 | PASS | ×1 | 17 | 2 | 6714 | 9.9 |

### humaneval_derivative / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 488 | 1.0 |
| 2 | PASS | — | 1 | 0 | 488 | 1.2 |
| 3 | PASS | — | 1 | 0 | 488 | 0.9 |
| 4 | PASS | ×1 | 2 | 1 | 976 | 1.9 |
| 5 | PASS | — | 1 | 0 | 488 | 1.0 |
| 6 | PASS | ×1 | 1 | 0 | 488 | 1.1 |
| 7 | PASS | ×1 | 2 | 1 | 979 | 2.4 |
| 8 | PASS | — | 1 | 0 | 488 | 1.1 |
| 9 | PASS | ×1 | 2 | 1 | 979 | 2.2 |
| 10 | PASS | ×1 | 2 | 1 | 1058 | 2.2 |

### humaneval_circular_shift / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 7442 | 9.0 |
| 2 | PASS | — | 17 | 2 | 7436 | 9.0 |
| 3 | PASS | ×1 | 17 | 2 | 7067 | 9.1 |
| 4 | PASS | ×1 | 17 | 2 | 7478 | 8.9 |
| 5 | PASS | — | 17 | 2 | 7475 | 9.1 |
| 6 | PASS | ×1 | 17 | 2 | 7495 | 9.1 |
| 7 | PASS | ×1 | 17 | 2 | 7383 | 8.9 |
| 8 | PASS | ×1 | 21 | 3 | 9794 | 9.9 |
| 9 | PASS | — | 17 | 2 | 7451 | 9.6 |
| 10 | PASS | ×1 | 17 | 2 | 7401 | 9.7 |

### humaneval_circular_shift / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 1075 | 4.3 |
| 2 | PASS | — | 1 | 0 | 541 | 1.2 |
| 3 | PASS | ×1 | 2 | 1 | 1751 | 5.2 |
| 4 | PASS | — | 1 | 0 | 1161 | 4.2 |
| 5 | PASS | — | 1 | 0 | 541 | 1.3 |
| 6 | PASS | ×1 | 1 | 0 | 550 | 1.3 |
| 7 | PASS | — | 1 | 0 | 735 | 2.2 |
| 8 | PASS | — | 1 | 0 | 1262 | 4.5 |
| 9 | PASS | — | 1 | 0 | 1190 | 4.1 |
| 10 | PASS | — | 1 | 0 | 1182 | 4.3 |

### spider_employee_manager / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 5953 | 6.8 |
| 2 | PASS | — | 17 | 2 | 5914 | 7.1 |
| 3 | PASS | ×1 | 17 | 2 | 5878 | 7.8 |
| 4 | PASS | — | 17 | 2 | 6122 | 7.9 |
| 5 | PASS | — | 17 | 2 | 6034 | 7.5 |
| 6 | PASS | ×1 | 17 | 2 | 5890 | 7.4 |
| 7 | PASS | ×1 | 21 | 3 | 7582 | 7.5 |
| 8 | PASS | — | 17 | 2 | 6026 | 7.5 |
| 9 | PASS | ×1 | 17 | 2 | 5930 | 8.1 |
| 10 | PASS | — | 17 | 2 | 6054 | 8.3 |

### spider_employee_manager / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 405 | 0.9 |
| 2 | PASS | — | 1 | 0 | 403 | 0.7 |
| 3 | PASS | ×1 | 2 | 1 | 781 | 1.5 |
| 4 | PASS | — | 1 | 0 | 403 | 0.7 |
| 5 | PASS | — | 1 | 0 | 406 | 1.1 |
| 6 | PASS | ×1 | 2 | 1 | 766 | 2.7 |
| 7 | PASS | — | 1 | 0 | 403 | 0.8 |
| 8 | PASS | — | 1 | 0 | 403 | 0.8 |
| 9 | PASS | — | 1 | 0 | 405 | 0.7 |
| 10 | PASS | — | 1 | 0 | 405 | 0.6 |

### spider_department_budget / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 5982 | 7.7 |
| 2 | PASS | ×1 | 21 | 3 | 7574 | 8.4 |
| 3 | PASS | ×1 | 17 | 2 | 5919 | 7.9 |
| 4 | PASS | — | 17 | 2 | 5978 | 7.9 |
| 5 | PASS | — | 17 | 2 | 5993 | 8.3 |
| 6 | PASS | ×1 | 17 | 2 | 5682 | 8.4 |
| 7 | PASS | — | 17 | 2 | 5926 | 7.8 |
| 8 | PASS | ×1 | 17 | 2 | 5900 | 8.4 |
| 9 | PASS | ×1 | 17 | 2 | 5708 | 8.3 |
| 10 | PASS | ×1 | 17 | 2 | 5953 | 8.1 |

### spider_department_budget / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 367 | 0.9 |
| 2 | PASS | — | 1 | 0 | 367 | 0.9 |
| 3 | PASS | ×1 | 1 | 0 | 367 | 1.0 |
| 4 | PASS | — | 1 | 0 | 367 | 0.9 |
| 5 | PASS | — | 1 | 0 | 367 | 0.9 |
| 6 | PASS | ×1 | 2 | 1 | 710 | 2.8 |
| 7 | PASS | — | 1 | 0 | 367 | 0.9 |
| 8 | PASS | — | 1 | 0 | 367 | 0.8 |
| 9 | PASS | ×1 | 2 | 1 | 724 | 1.7 |
| 10 | PASS | — | 1 | 0 | 367 | 0.8 |

### spider_product_popularity / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 6541 | 8.8 |
| 2 | PASS | — | 17 | 2 | 6307 | 8.1 |
| 3 | PASS | — | 17 | 2 | 6527 | 7.5 |
| 4 | PASS | ×1 | 17 | 2 | 6177 | 7.9 |
| 5 | PASS | ×1 | 17 | 2 | 6313 | 9.4 |
| 6 | PASS | ×1 | 17 | 2 | 6606 | 9.6 |
| 7 | PASS | ×1 | 17 | 2 | 6540 | 7.5 |
| 8 | PASS | — | 21 | 3 | 8136 | 9.4 |
| 9 | PASS | — | 17 | 2 | 6444 | 8.6 |
| 10 | PASS | ×1 | 17 | 2 | 6276 | 8.6 |

### spider_product_popularity / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 391 | 0.9 |
| 2 | PASS | — | 1 | 0 | 391 | 0.9 |
| 3 | PASS | — | 1 | 0 | 391 | 0.9 |
| 4 | PASS | — | 1 | 0 | 391 | 0.8 |
| 5 | PASS | ×1 | 2 | 1 | 901 | 2.6 |
| 6 | PASS | ×1 | 1 | 0 | 391 | 1.0 |
| 7 | PASS | ×1 | 2 | 1 | 904 | 2.8 |
| 8 | PASS | — | 1 | 0 | 391 | 1.0 |
| 9 | PASS | — | 1 | 0 | 391 | 0.9 |
| 10 | PASS | — | 1 | 0 | 391 | 0.9 |

## Failures

**toolbench_weather_pipeline / ACP**
- trial 9: ABORTED [noise×1]

