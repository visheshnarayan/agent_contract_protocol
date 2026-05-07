# Benchmark Run: 2026-04-12_015953_v2-ps-eps0.5

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-12_015953_v2-ps-eps0.5` |
| Date / Time | 2026-04-12 01:59:53 |
| Label | v2-ps-eps0.5 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 10 |
| Noise rate (ε) | 0.5 |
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
| `toolbench_weather_pipeline` | 1.00 | 0.90 | +0.10 | **ACP** |
| `humaneval_fib4` | 1.00 | 1.00 | +0.00 | Tied |
| `humaneval_derivative` | 1.00 | 1.00 | +0.00 | Tied |
| `humaneval_circular_shift` | 1.00 | 1.00 | +0.00 | Tied |
| `spider_employee_manager` | 1.00 | 1.00 | +0.00 | Tied |
| `spider_department_budget` | 1.00 | 1.00 | +0.00 | Tied |
| `spider_product_popularity` | 1.00 | 1.00 | +0.00 | Tied |
| **Mean** | **1.00** | **0.99** | **+0.01** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 10 | 8 | 2 | 1.00 | 1.00 |
| `humaneval_has_close_elements` | MCP | 10 | 6 | 4 | 1.00 | 1.00 |
| `humaneval_sort_third` | ACP | 10 | 9 | 1 | 1.00 | 1.00 |
| `humaneval_sort_third` | MCP | 10 | 4 | 6 | 1.00 | 1.00 |
| `spider_concert_hall` | ACP | 10 | 9 | 1 | 1.00 | 1.00 |
| `spider_concert_hall` | MCP | 10 | 5 | 5 | 1.00 | 1.00 |
| `spider_student_advisor` | ACP | 10 | 8 | 2 | 1.00 | 1.00 |
| `spider_student_advisor` | MCP | 10 | 6 | 4 | 1.00 | 1.00 |
| `toolbench_weather_pipeline` | ACP | 10 | 8 | 2 | 1.00 | 1.00 |
| `toolbench_weather_pipeline` | MCP | 10 | 6 | 4 | 1.00 | 1.00 |
| `humaneval_fib4` | ACP | 10 | 9 | 1 | 1.00 | 1.00 |
| `humaneval_fib4` | MCP | 10 | 5 | 5 | 1.00 | 1.00 |
| `humaneval_derivative` | ACP | 10 | 10 | 0 | 1.00 | — |
| `humaneval_derivative` | MCP | 10 | 7 | 3 | 1.00 | 1.00 |
| `humaneval_circular_shift` | ACP | 10 | 10 | 0 | 1.00 | — |
| `humaneval_circular_shift` | MCP | 10 | 6 | 4 | 1.00 | 1.00 |
| `spider_employee_manager` | ACP | 10 | 9 | 1 | 1.00 | 1.00 |
| `spider_employee_manager` | MCP | 10 | 7 | 3 | 1.00 | 1.00 |
| `spider_department_budget` | ACP | 10 | 6 | 4 | 1.00 | 1.00 |
| `spider_department_budget` | MCP | 10 | 3 | 7 | 1.00 | 1.00 |
| `spider_product_popularity` | ACP | 10 | 8 | 2 | 1.00 | 1.00 |
| `spider_product_popularity` | MCP | 10 | 5 | 5 | 1.00 | 1.00 |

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
| `toolbench_weather_pipeline` | MCP | 9 | 1 | 0 | 0 | 0.90 | 1.00 | 0.10 |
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
| `humaneval_has_close_elements` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 6962 | 8.8 |
| `humaneval_has_close_elements` | MCP | 1.00 | 1.4 | 0.4 | — | 669 | 1.8 |
| `humaneval_sort_third` | ACP | 1.00 | 18.2 | 2.3 | 2.3 | 8557 | 10.2 |
| `humaneval_sort_third` | MCP | 1.00 | 1.1 | 0.1 | — | 629 | 1.9 |
| `spider_concert_hall` | ACP | 1.00 | 17.4 | 2.1 | 2.1 | 6426 | 8.6 |
| `spider_concert_hall` | MCP | 1.00 | 1.5 | 0.5 | — | 602 | 1.5 |
| `spider_student_advisor` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 5644 | 9.0 |
| `spider_student_advisor` | MCP | 1.00 | 1.4 | 0.4 | — | 475 | 1.3 |
| `toolbench_weather_pipeline` | ACP | 1.00 | 16.2 | 1.8 | 1.8 | 7204 | 9.8 |
| `toolbench_weather_pipeline` | MCP | 0.90 | 1.4 | 0.4 | — | 766 | 1.7 |
| `humaneval_fib4` | ACP | 1.00 | 17.8 | 2.2 | 2.2 | 9632 | 10.9 |
| `humaneval_fib4` | MCP | 1.00 | 1.4 | 0.4 | — | 979 | 2.3 |
| `humaneval_derivative` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 6837 | 9.2 |
| `humaneval_derivative` | MCP | 1.00 | 1.6 | 0.6 | — | 779 | 1.6 |
| `humaneval_circular_shift` | ACP | 1.00 | 17.8 | 2.2 | 2.2 | 7887 | 9.0 |
| `humaneval_circular_shift` | MCP | 1.00 | 1.3 | 0.3 | — | 950 | 2.8 |
| `spider_employee_manager` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 5948 | 7.2 |
| `spider_employee_manager` | MCP | 1.00 | 1.3 | 0.3 | — | 513 | 1.1 |
| `spider_department_budget` | ACP | 1.00 | 18.2 | 2.3 | 2.3 | 6600 | 8.5 |
| `spider_department_budget` | MCP | 1.00 | 1.1 | 0.1 | — | 416 | 1.1 |
| `spider_product_popularity` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 6387 | 8.3 |
| `spider_product_popularity` | MCP | 1.00 | 1.2 | 0.2 | — | 480 | 1.3 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `humaneval_has_close_elements` | 6962 | 669 | 0.1× |
| `humaneval_sort_third` | 8557 | 629 | 0.1× |
| `spider_concert_hall` | 6426 | 602 | 0.1× |
| `spider_student_advisor` | 5644 | 475 | 0.1× |
| `toolbench_weather_pipeline` | 7204 | 766 | 0.1× |
| `humaneval_fib4` | 9632 | 979 | 0.1× |
| `humaneval_derivative` | 6837 | 779 | 0.1× |
| `humaneval_circular_shift` | 7887 | 950 | 0.1× |
| `spider_employee_manager` | 5948 | 513 | 0.1× |
| `spider_department_budget` | 6600 | 416 | 0.1× |
| `spider_product_popularity` | 6387 | 480 | 0.1× |
| **Mean** | **7099** | **660** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### humaneval_has_close_elements / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 6854 | 8.5 |
| 2 | PASS | ×1 | 17 | 2 | 7503 | 10.1 |
| 3 | PASS | ×1 | 17 | 2 | 6797 | 8.7 |
| 4 | PASS | — | 17 | 2 | 6753 | 7.4 |
| 5 | PASS | ×1 | 17 | 2 | 7452 | 9.0 |
| 6 | PASS | — | 17 | 2 | 6796 | 7.6 |
| 7 | PASS | ×1 | 17 | 2 | 6714 | 9.3 |
| 8 | PASS | ×1 | 17 | 2 | 6577 | 8.6 |
| 9 | PASS | ×1 | 17 | 2 | 6712 | 9.4 |
| 10 | PASS | ×1 | 17 | 2 | 7467 | 9.2 |

### humaneval_has_close_elements / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 472 | 1.2 |
| 2 | PASS | ×1 | 1 | 0 | 472 | 1.0 |
| 3 | PASS | ×1 | 2 | 1 | 1016 | 4.0 |
| 4 | PASS | — | 1 | 0 | 472 | 1.1 |
| 5 | PASS | ×1 | 1 | 0 | 472 | 1.2 |
| 6 | PASS | — | 1 | 0 | 472 | 1.0 |
| 7 | PASS | ×1 | 2 | 1 | 968 | 3.0 |
| 8 | PASS | ×1 | 2 | 1 | 911 | 2.0 |
| 9 | PASS | ×1 | 2 | 1 | 960 | 2.3 |
| 10 | PASS | — | 1 | 0 | 472 | 1.3 |

### humaneval_sort_third / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 10367 | 10.9 |
| 2 | PASS | ×1 | 17 | 2 | 7681 | 11.3 |
| 3 | PASS | ×1 | 21 | 3 | 11591 | 13.7 |
| 4 | PASS | ×1 | 17 | 2 | 7457 | 10.5 |
| 5 | PASS | ×1 | 17 | 2 | 7442 | 8.2 |
| 6 | PASS | ×1 | 17 | 2 | 7488 | 8.6 |
| 7 | PASS | — | 17 | 2 | 7826 | 9.0 |
| 8 | PASS | ×1 | 17 | 2 | 7830 | 9.8 |
| 9 | PASS | ×1 | 21 | 3 | 10427 | 11.7 |
| 10 | PASS | ×1 | 17 | 2 | 7464 | 8.6 |

### humaneval_sort_third / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 2 | 1 | 1176 | 3.7 |
| 2 | PASS | ×1 | 1 | 0 | 577 | 1.4 |
| 3 | PASS | — | 1 | 0 | 567 | 1.5 |
| 4 | PASS | ×1 | 1 | 0 | 566 | 1.5 |
| 5 | PASS | — | 1 | 0 | 566 | 1.9 |
| 6 | PASS | ×1 | 1 | 0 | 577 | 1.6 |
| 7 | PASS | — | 1 | 0 | 566 | 1.7 |
| 8 | PASS | — | 1 | 0 | 566 | 2.7 |
| 9 | PASS | — | 1 | 0 | 566 | 1.5 |
| 10 | PASS | — | 1 | 0 | 566 | 1.5 |

### spider_concert_hall / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 6257 | 11.1 |
| 2 | PASS | ×1 | 17 | 2 | 6198 | 7.9 |
| 3 | PASS | ×1 | 17 | 2 | 6146 | 7.7 |
| 4 | PASS | ×1 | 17 | 2 | 6396 | 7.8 |
| 5 | PASS | ×1 | 17 | 2 | 6290 | 8.4 |
| 6 | PASS | ×1 | 17 | 2 | 6300 | 9.5 |
| 7 | PASS | — | 17 | 2 | 6379 | 8.7 |
| 8 | PASS | ×1 | 17 | 2 | 6111 | 8.3 |
| 9 | PASS | ×1 | 21 | 3 | 8133 | 8.5 |
| 10 | PASS | ×1 | 17 | 2 | 6048 | 7.7 |

### spider_concert_hall / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 2 | 1 | 785 | 1.9 |
| 2 | PASS | — | 1 | 0 | 399 | 1.1 |
| 3 | PASS | ×1 | 2 | 1 | 804 | 2.0 |
| 4 | PASS | — | 1 | 0 | 399 | 0.9 |
| 5 | PASS | — | 1 | 0 | 399 | 1.5 |
| 6 | PASS | ×1 | 2 | 1 | 842 | 1.8 |
| 7 | PASS | — | 1 | 0 | 399 | 0.9 |
| 8 | PASS | ×1 | 2 | 1 | 790 | 1.9 |
| 9 | PASS | — | 1 | 0 | 399 | 1.1 |
| 10 | PASS | ×1 | 2 | 1 | 803 | 1.8 |

### spider_student_advisor / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 5464 | 7.1 |
| 2 | PASS | ×1 | 17 | 2 | 5751 | 10.2 |
| 3 | PASS | ×1 | 17 | 2 | 5642 | 7.1 |
| 4 | PASS | ×1 | 17 | 2 | 5642 | 8.6 |
| 5 | PASS | ×1 | 17 | 2 | 5537 | 14.1 |
| 6 | PASS | ×1 | 17 | 2 | 5754 | 9.4 |
| 7 | PASS | ×1 | 17 | 2 | 5626 | 8.4 |
| 8 | PASS | — | 17 | 2 | 5572 | 10.0 |
| 9 | PASS | ×1 | 17 | 2 | 5657 | 7.7 |
| 10 | PASS | — | 17 | 2 | 5794 | 7.4 |

### spider_student_advisor / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 2 | 1 | 672 | 1.6 |
| 2 | PASS | ×1 | 1 | 0 | 341 | 2.2 |
| 3 | PASS | ×1 | 2 | 1 | 684 | 1.7 |
| 4 | PASS | ×1 | 2 | 1 | 678 | 1.8 |
| 5 | PASS | ×1 | 2 | 1 | 672 | 2.0 |
| 6 | PASS | ×1 | 1 | 0 | 341 | 0.7 |
| 7 | PASS | — | 1 | 0 | 341 | 0.7 |
| 8 | PASS | — | 1 | 0 | 341 | 0.9 |
| 9 | PASS | — | 1 | 0 | 341 | 0.9 |
| 10 | PASS | — | 1 | 0 | 341 | 0.9 |

### toolbench_weather_pipeline / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 7477 | 9.2 |
| 2 | PASS | ×1 | 17 | 2 | 7554 | 10.0 |
| 3 | PASS | ×1 | 17 | 2 | 7640 | 9.6 |
| 4 | PASS | — | 13 | 1 | 5668 | 7.8 |
| 5 | PASS | ×1 | 17 | 2 | 7406 | 12.5 |
| 6 | PASS | ×1 | 17 | 2 | 7651 | 9.4 |
| 7 | PASS | ×1 | 17 | 2 | 7728 | 9.5 |
| 8 | PASS | — | 17 | 2 | 7635 | 12.0 |
| 9 | PASS | ×1 | 13 | 1 | 5824 | 9.1 |
| 10 | PASS | ×1 | 17 | 2 | 7461 | 9.0 |

### toolbench_weather_pipeline / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 547 | 1.0 |
| 2 | PASS | — | 1 | 0 | 550 | 1.6 |
| 3 | PASS | — | 1 | 0 | 547 | 1.0 |
| 4 | PASS | — | 1 | 0 | 547 | 1.2 |
| 5 | PASS | ×1 | 2 | 1 | 1076 | 2.3 |
| 6 | PASS | ×1 | 2 | 1 | 1084 | 2.4 |
| 7 | PASS | ×1 | 2 | 1 | 1135 | 2.2 |
| 8 | PASS | — | 1 | 0 | 547 | 0.9 |
| 9 | PASS | ×1 | 1 | 0 | 547 | 2.1 |
| 10 | PASS | ×1 | 2 | 1 | 1078 | 2.4 |

### humaneval_fib4 / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 13477 | 14.7 |
| 2 | PASS | ×1 | 17 | 2 | 8612 | 10.4 |
| 3 | PASS | ×1 | 17 | 2 | 8380 | 10.0 |
| 4 | PASS | ×1 | 17 | 2 | 8742 | 9.9 |
| 5 | PASS | — | 17 | 2 | 8952 | 9.9 |
| 6 | PASS | ×1 | 17 | 2 | 8830 | 9.0 |
| 7 | PASS | ×1 | 17 | 2 | 8587 | 9.3 |
| 8 | PASS | ×1 | 21 | 3 | 13349 | 15.2 |
| 9 | PASS | ×1 | 17 | 2 | 8654 | 10.1 |
| 10 | PASS | ×1 | 17 | 2 | 8738 | 10.7 |

### humaneval_fib4 / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 721 | 2.1 |
| 2 | PASS | ×1 | 2 | 1 | 1364 | 3.0 |
| 3 | PASS | ×1 | 2 | 1 | 1437 | 3.3 |
| 4 | PASS | — | 1 | 0 | 721 | 2.0 |
| 5 | PASS | — | 1 | 0 | 696 | 1.6 |
| 6 | PASS | ×1 | 1 | 0 | 678 | 1.5 |
| 7 | PASS | ×1 | 2 | 1 | 1308 | 2.7 |
| 8 | PASS | — | 1 | 0 | 668 | 1.4 |
| 9 | PASS | ×1 | 2 | 1 | 1491 | 3.3 |
| 10 | PASS | — | 1 | 0 | 707 | 2.1 |

### humaneval_derivative / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 6716 | 8.5 |
| 2 | PASS | ×1 | 17 | 2 | 6767 | 8.5 |
| 3 | PASS | ×1 | 17 | 2 | 6994 | 12.5 |
| 4 | PASS | ×1 | 17 | 2 | 6608 | 8.9 |
| 5 | PASS | ×1 | 17 | 2 | 7214 | 9.8 |
| 6 | PASS | ×1 | 17 | 2 | 6909 | 8.9 |
| 7 | PASS | ×1 | 17 | 2 | 7018 | 9.0 |
| 8 | PASS | ×1 | 17 | 2 | 7139 | 9.4 |
| 9 | PASS | ×1 | 17 | 2 | 6525 | 8.1 |
| 10 | PASS | ×1 | 17 | 2 | 6476 | 8.5 |

### humaneval_derivative / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 488 | 0.9 |
| 2 | PASS | — | 1 | 0 | 488 | 1.0 |
| 3 | PASS | ×1 | 2 | 1 | 979 | 1.7 |
| 4 | PASS | ×1 | 2 | 1 | 939 | 1.9 |
| 5 | PASS | — | 1 | 0 | 488 | 1.2 |
| 6 | PASS | — | 1 | 0 | 488 | 1.0 |
| 7 | PASS | ×1 | 2 | 1 | 948 | 1.6 |
| 8 | PASS | ×1 | 2 | 1 | 976 | 2.0 |
| 9 | PASS | ×1 | 2 | 1 | 946 | 1.9 |
| 10 | PASS | ×1 | 2 | 1 | 1050 | 2.7 |

### humaneval_circular_shift / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 7400 | 8.8 |
| 2 | PASS | ×1 | 21 | 3 | 9845 | 9.7 |
| 3 | PASS | ×1 | 17 | 2 | 7454 | 9.1 |
| 4 | PASS | ×1 | 17 | 2 | 7456 | 9.5 |
| 5 | PASS | ×1 | 17 | 2 | 7369 | 8.3 |
| 6 | PASS | ×1 | 17 | 2 | 7301 | 8.2 |
| 7 | PASS | ×1 | 17 | 2 | 7478 | 8.9 |
| 8 | PASS | ×1 | 21 | 3 | 9845 | 9.8 |
| 9 | PASS | ×1 | 17 | 2 | 7208 | 8.4 |
| 10 | PASS | ×1 | 17 | 2 | 7517 | 9.4 |

### humaneval_circular_shift / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 1079 | 3.8 |
| 2 | PASS | — | 1 | 0 | 536 | 1.7 |
| 3 | PASS | ×1 | 1 | 0 | 536 | 1.3 |
| 4 | PASS | ×1 | 2 | 1 | 1078 | 2.0 |
| 5 | PASS | — | 1 | 0 | 536 | 1.1 |
| 6 | PASS | ×1 | 2 | 1 | 1050 | 2.9 |
| 7 | PASS | ×1 | 1 | 0 | 1260 | 4.6 |
| 8 | PASS | — | 1 | 0 | 1186 | 4.2 |
| 9 | PASS | ×1 | 2 | 1 | 1708 | 5.0 |
| 10 | PASS | ×1 | 1 | 0 | 536 | 1.5 |

### spider_employee_manager / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 5829 | 6.7 |
| 2 | PASS | ×1 | 17 | 2 | 5941 | 7.2 |
| 3 | PASS | ×1 | 17 | 2 | 5880 | 7.0 |
| 4 | PASS | — | 17 | 2 | 5947 | 6.9 |
| 5 | PASS | ×1 | 17 | 2 | 6076 | 8.1 |
| 6 | PASS | ×1 | 17 | 2 | 5875 | 8.2 |
| 7 | PASS | ×1 | 17 | 2 | 6002 | 7.1 |
| 8 | PASS | ×1 | 17 | 2 | 5827 | 6.8 |
| 9 | PASS | ×1 | 17 | 2 | 5993 | 6.6 |
| 10 | PASS | ×1 | 17 | 2 | 6108 | 7.8 |

### spider_employee_manager / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 2 | 1 | 762 | 1.7 |
| 2 | PASS | ×1 | 1 | 0 | 403 | 0.7 |
| 3 | PASS | ×1 | 2 | 1 | 767 | 1.3 |
| 4 | PASS | — | 1 | 0 | 403 | 0.8 |
| 5 | PASS | — | 1 | 0 | 403 | 2.0 |
| 6 | PASS | — | 1 | 0 | 403 | 0.9 |
| 7 | PASS | ×1 | 1 | 0 | 405 | 0.9 |
| 8 | PASS | ×1 | 2 | 1 | 779 | 1.3 |
| 9 | PASS | ×1 | 1 | 0 | 403 | 0.9 |
| 10 | PASS | ×1 | 1 | 0 | 403 | 0.7 |

### spider_department_budget / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 8896 | 10.7 |
| 2 | PASS | — | 17 | 2 | 5969 | 9.3 |
| 3 | PASS | — | 17 | 2 | 5955 | 7.6 |
| 4 | PASS | ×1 | 21 | 3 | 7748 | 8.5 |
| 5 | PASS | ×1 | 17 | 2 | 5932 | 7.8 |
| 6 | PASS | ×1 | 17 | 2 | 5890 | 8.2 |
| 7 | PASS | ×1 | 21 | 3 | 7892 | 8.9 |
| 8 | PASS | ×1 | 17 | 2 | 5875 | 7.2 |
| 9 | PASS | — | 17 | 2 | 5886 | 7.7 |
| 10 | PASS | — | 17 | 2 | 5957 | 8.9 |

### spider_department_budget / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 367 | 0.9 |
| 2 | PASS | — | 1 | 0 | 367 | 1.0 |
| 3 | PASS | — | 1 | 0 | 367 | 0.9 |
| 4 | PASS | ×1 | 1 | 0 | 367 | 1.1 |
| 5 | PASS | ×1 | 2 | 1 | 853 | 3.0 |
| 6 | PASS | — | 1 | 0 | 367 | 0.8 |
| 7 | PASS | ×1 | 1 | 0 | 367 | 0.9 |
| 8 | PASS | — | 1 | 0 | 367 | 0.9 |
| 9 | PASS | — | 1 | 0 | 367 | 1.1 |
| 10 | PASS | — | 1 | 0 | 367 | 0.9 |

### spider_product_popularity / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 6254 | 7.7 |
| 2 | PASS | — | 17 | 2 | 6531 | 9.3 |
| 3 | PASS | ×1 | 17 | 2 | 6085 | 7.7 |
| 4 | PASS | ×1 | 17 | 2 | 6538 | 8.8 |
| 5 | PASS | ×1 | 17 | 2 | 6291 | 8.2 |
| 6 | PASS | ×1 | 17 | 2 | 6259 | 7.5 |
| 7 | PASS | ×1 | 17 | 2 | 6549 | 7.7 |
| 8 | PASS | ×1 | 17 | 2 | 6460 | 8.4 |
| 9 | PASS | ×1 | 17 | 2 | 6496 | 9.8 |
| 10 | PASS | ×1 | 17 | 2 | 6408 | 8.0 |

### spider_product_popularity / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 391 | 1.3 |
| 2 | PASS | — | 1 | 0 | 391 | 1.1 |
| 3 | PASS | — | 1 | 0 | 391 | 0.8 |
| 4 | PASS | — | 1 | 0 | 391 | 1.0 |
| 5 | PASS | ×1 | 2 | 1 | 905 | 2.9 |
| 6 | PASS | ×1 | 1 | 0 | 391 | 0.8 |
| 7 | PASS | — | 1 | 0 | 391 | 1.0 |
| 8 | PASS | ×1 | 1 | 0 | 391 | 0.9 |
| 9 | PASS | ×1 | 2 | 1 | 763 | 1.9 |
| 10 | PASS | ×1 | 1 | 0 | 391 | 0.8 |

## Failures

**toolbench_weather_pipeline / MCP**
- trial 1: ORACLE_FAIL [noise×1]

