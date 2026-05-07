# Benchmark Run: 2026-04-21_025427_v5-sem-eps0.6

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-21_025427_v5-sem-eps0.6` |
| Date / Time | 2026-04-21 02:54:27 |
| Label | v5-sem-eps0.6 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 10 |
| Noise rate (ε) | 0.6 |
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
| `humaneval_has_close_elements` | 1.00 | 0.60 | +0.40 | **ACP** |
| `humaneval_sort_third` | 1.00 | 0.30 | +0.70 | **ACP** |
| `spider_concert_hall` | 1.00 | 0.40 | +0.60 | **ACP** |
| `spider_student_advisor` | 1.00 | 0.40 | +0.60 | **ACP** |
| `toolbench_weather_pipeline` | 1.00 | 0.50 | +0.50 | **ACP** |
| `humaneval_fib4` | 1.00 | 0.30 | +0.70 | **ACP** |
| `humaneval_derivative` | 1.00 | 0.50 | +0.50 | **ACP** |
| `humaneval_circular_shift` | 1.00 | 0.30 | +0.70 | **ACP** |
| `spider_employee_manager` | 1.00 | 0.30 | +0.70 | **ACP** |
| `spider_department_budget` | 1.00 | 0.40 | +0.60 | **ACP** |
| `spider_product_popularity` | 1.00 | 0.40 | +0.60 | **ACP** |
| **Mean** | **1.00** | **0.40** | **+0.60** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 10 | 8 | 2 | 1.00 | 1.00 |
| `humaneval_has_close_elements` | MCP | 10 | 4 | 6 | 1.00 | 1.00 |
| `humaneval_sort_third` | ACP | 10 | 10 | 0 | 1.00 | — |
| `humaneval_sort_third` | MCP | 10 | 7 | 3 | 1.00 | 1.00 |
| `spider_concert_hall` | ACP | 10 | 10 | 0 | 1.00 | — |
| `spider_concert_hall` | MCP | 10 | 6 | 4 | 1.00 | 1.00 |
| `spider_student_advisor` | ACP | 10 | 9 | 1 | 1.00 | 1.00 |
| `spider_student_advisor` | MCP | 10 | 6 | 4 | 1.00 | 1.00 |
| `toolbench_weather_pipeline` | ACP | 10 | 9 | 1 | 1.00 | 1.00 |
| `toolbench_weather_pipeline` | MCP | 10 | 5 | 5 | 1.00 | 1.00 |
| `humaneval_fib4` | ACP | 10 | 10 | 0 | 1.00 | — |
| `humaneval_fib4` | MCP | 10 | 7 | 3 | 1.00 | 1.00 |
| `humaneval_derivative` | ACP | 10 | 10 | 0 | 1.00 | — |
| `humaneval_derivative` | MCP | 10 | 5 | 5 | 1.00 | 1.00 |
| `humaneval_circular_shift` | ACP | 10 | 9 | 1 | 1.00 | 1.00 |
| `humaneval_circular_shift` | MCP | 10 | 7 | 3 | 1.00 | 1.00 |
| `spider_employee_manager` | ACP | 10 | 9 | 1 | 1.00 | 1.00 |
| `spider_employee_manager` | MCP | 10 | 7 | 3 | 1.00 | 1.00 |
| `spider_department_budget` | ACP | 10 | 10 | 0 | 1.00 | — |
| `spider_department_budget` | MCP | 10 | 6 | 4 | 1.00 | 1.00 |
| `spider_product_popularity` | ACP | 10 | 9 | 1 | 1.00 | 1.00 |
| `spider_product_popularity` | MCP | 10 | 6 | 4 | 1.00 | 1.00 |

## Confusion Matrix

**TP** = committed + oracle passed  **FP** = committed + oracle failed (wrong answer committed — critical MCP risk)  **FN** = aborted + oracle would pass last output (Strictness Tax)  **TN** = aborted + oracle also fails (correct abort)

| Scenario | Protocol | TP | FP | FN | TN | Precision | Recall | FP Rate |
|---|---|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_has_close_elements` | MCP | 6 | 4 | 0 | 0 | 0.60 | 1.00 | 0.40 |
| `humaneval_sort_third` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_sort_third` | MCP | 3 | 7 | 0 | 0 | 0.30 | 1.00 | 0.70 |
| `spider_concert_hall` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_concert_hall` | MCP | 4 | 6 | 0 | 0 | 0.40 | 1.00 | 0.60 |
| `spider_student_advisor` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_student_advisor` | MCP | 4 | 6 | 0 | 0 | 0.40 | 1.00 | 0.60 |
| `toolbench_weather_pipeline` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `toolbench_weather_pipeline` | MCP | 5 | 5 | 0 | 0 | 0.50 | 1.00 | 0.50 |
| `humaneval_fib4` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_fib4` | MCP | 3 | 7 | 0 | 0 | 0.30 | 1.00 | 0.70 |
| `humaneval_derivative` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_derivative` | MCP | 5 | 5 | 0 | 0 | 0.50 | 1.00 | 0.50 |
| `humaneval_circular_shift` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_circular_shift` | MCP | 3 | 7 | 0 | 0 | 0.30 | 1.00 | 0.70 |
| `spider_employee_manager` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_employee_manager` | MCP | 3 | 7 | 0 | 0 | 0.30 | 1.00 | 0.70 |
| `spider_department_budget` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_department_budget` | MCP | 4 | 6 | 0 | 0 | 0.40 | 1.00 | 0.60 |
| `spider_product_popularity` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_product_popularity` | MCP | 4 | 6 | 0 | 0 | 0.40 | 1.00 | 0.60 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 1.00 | 19.8 | 2.7 | 2.7 | 8300 | 9.9 |
| `humaneval_has_close_elements` | MCP | 0.60 | 1.0 | 0.0 | — | 472 | 1.3 |
| `humaneval_sort_third` | ACP | 1.00 | 21.0 | 3.0 | 3.0 | 10205 | 11.7 |
| `humaneval_sort_third` | MCP | 0.30 | 1.0 | 0.0 | — | 566 | 1.7 |
| `spider_concert_hall` | ACP | 1.00 | 20.2 | 2.8 | 2.8 | 7742 | 10.5 |
| `spider_concert_hall` | MCP | 0.40 | 1.0 | 0.0 | — | 399 | 1.3 |
| `spider_student_advisor` | ACP | 1.00 | 17.8 | 2.2 | 2.2 | 5928 | 9.4 |
| `spider_student_advisor` | MCP | 0.40 | 1.0 | 0.0 | — | 341 | 1.0 |
| `toolbench_weather_pipeline` | ACP | 1.00 | 17.4 | 2.1 | 2.1 | 7818 | 10.9 |
| `toolbench_weather_pipeline` | MCP | 0.50 | 1.0 | 0.0 | — | 547 | 1.3 |
| `humaneval_fib4` | ACP | 1.00 | 20.2 | 2.8 | 2.8 | 10995 | 12.8 |
| `humaneval_fib4` | MCP | 0.30 | 1.0 | 0.0 | — | 693 | 1.9 |
| `humaneval_derivative` | ACP | 1.00 | 21.0 | 3.0 | 3.0 | 9026 | 10.8 |
| `humaneval_derivative` | MCP | 0.50 | 1.0 | 0.0 | — | 499 | 1.2 |
| `humaneval_circular_shift` | ACP | 1.00 | 20.6 | 2.9 | 2.9 | 9408 | 12.4 |
| `humaneval_circular_shift` | MCP | 0.30 | 1.0 | 0.0 | — | 790 | 2.8 |
| `spider_employee_manager` | ACP | 1.00 | 17.8 | 2.2 | 2.2 | 6281 | 8.0 |
| `spider_employee_manager` | MCP | 0.30 | 1.0 | 0.0 | — | 404 | 1.4 |
| `spider_department_budget` | ACP | 1.00 | 19.8 | 2.7 | 2.7 | 7182 | 9.7 |
| `spider_department_budget` | MCP | 0.40 | 1.0 | 0.0 | — | 367 | 1.2 |
| `spider_product_popularity` | ACP | 1.00 | 19.4 | 2.6 | 2.6 | 7531 | 10.4 |
| `spider_product_popularity` | MCP | 0.40 | 1.0 | 0.0 | — | 391 | 1.2 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `humaneval_has_close_elements` | 8300 | 472 | 0.1× |
| `humaneval_sort_third` | 10205 | 566 | 0.1× |
| `spider_concert_hall` | 7742 | 399 | 0.1× |
| `spider_student_advisor` | 5928 | 341 | 0.1× |
| `toolbench_weather_pipeline` | 7818 | 547 | 0.1× |
| `humaneval_fib4` | 10995 | 693 | 0.1× |
| `humaneval_derivative` | 9026 | 499 | 0.1× |
| `humaneval_circular_shift` | 9408 | 790 | 0.1× |
| `spider_employee_manager` | 6281 | 404 | 0.1× |
| `spider_department_budget` | 7182 | 367 | 0.1× |
| `spider_product_popularity` | 7531 | 391 | 0.1× |
| **Mean** | **8220** | **497** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### humaneval_has_close_elements / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 8882 | 9.5 |
| 2 | PASS | ×1 | 21 | 3 | 9272 | 10.6 |
| 3 | PASS | ×1 | 21 | 3 | 8815 | 10.4 |
| 4 | PASS | ×1 | 21 | 3 | 8809 | 9.1 |
| 5 | PASS | ×1 | 21 | 3 | 8984 | 9.5 |
| 6 | PASS | ×1 | 17 | 2 | 6761 | 10.1 |
| 7 | PASS | ×1 | 21 | 3 | 8913 | 10.2 |
| 8 | PASS | — | 17 | 2 | 6828 | 10.2 |
| 9 | PASS | — | 17 | 2 | 6822 | 9.6 |
| 10 | PASS | ×1 | 21 | 3 | 8916 | 10.1 |

### humaneval_has_close_elements / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 472 | 1.3 |
| 2 | PASS | ×1 | 1 | 0 | 472 | 1.2 |
| 3 | PASS | ×1 | 1 | 0 | 472 | 1.2 |
| 4 | PASS | ×1 | 1 | 0 | 472 | 1.9 |
| 5 | PASS | — | 1 | 0 | 472 | 1.2 |
| 6 | PASS | — | 1 | 0 | 472 | 1.0 |
| 7 | PASS | — | 1 | 0 | 472 | 1.7 |
| 8 | PASS | — | 1 | 0 | 472 | 1.1 |
| 9 | PASS | — | 1 | 0 | 472 | 1.0 |
| 10 | PASS | — | 1 | 0 | 472 | 1.4 |

### humaneval_sort_third / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 10615 | 13.2 |
| 2 | PASS | ×1 | 21 | 3 | 9786 | 10.6 |
| 3 | PASS | ×1 | 21 | 3 | 10250 | 11.6 |
| 4 | PASS | ×1 | 21 | 3 | 9916 | 9.9 |
| 5 | PASS | ×1 | 21 | 3 | 9762 | 12.8 |
| 6 | PASS | ×1 | 21 | 3 | 10609 | 11.5 |
| 7 | PASS | ×1 | 21 | 3 | 10161 | 11.8 |
| 8 | PASS | ×1 | 21 | 3 | 10640 | 11.3 |
| 9 | PASS | ×1 | 21 | 3 | 10180 | 12.9 |
| 10 | PASS | ×1 | 21 | 3 | 10134 | 11.5 |

### humaneval_sort_third / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 551 | 1.6 |
| 2 | PASS | ×1 | 1 | 0 | 569 | 2.0 |
| 3 | PASS | ×1 | 1 | 0 | 571 | 1.4 |
| 4 | PASS | — | 1 | 0 | 567 | 2.1 |
| 5 | PASS | ×1 | 1 | 0 | 577 | 1.6 |
| 6 | PASS | ×1 | 1 | 0 | 569 | 1.9 |
| 7 | PASS | — | 1 | 0 | 567 | 1.5 |
| 8 | PASS | ×1 | 1 | 0 | 551 | 1.6 |
| 9 | PASS | — | 1 | 0 | 567 | 1.6 |
| 10 | PASS | ×1 | 1 | 0 | 567 | 1.6 |

### spider_concert_hall / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 8154 | 11.7 |
| 2 | PASS | ×1 | 17 | 2 | 6298 | 10.4 |
| 3 | PASS | ×1 | 17 | 2 | 6133 | 9.0 |
| 4 | PASS | ×1 | 21 | 3 | 8158 | 10.3 |
| 5 | PASS | ×1 | 21 | 3 | 8080 | 11.4 |
| 6 | PASS | ×1 | 21 | 3 | 8013 | 10.4 |
| 7 | PASS | ×1 | 21 | 3 | 8380 | 11.3 |
| 8 | PASS | ×1 | 21 | 3 | 8047 | 9.7 |
| 9 | PASS | ×1 | 21 | 3 | 8147 | 10.4 |
| 10 | PASS | ×1 | 21 | 3 | 8007 | 9.9 |

### spider_concert_hall / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 399 | 2.3 |
| 2 | PASS | — | 1 | 0 | 399 | 1.9 |
| 3 | PASS | — | 1 | 0 | 399 | 1.0 |
| 4 | PASS | — | 1 | 0 | 399 | 0.9 |
| 5 | PASS | ×1 | 1 | 0 | 399 | 1.2 |
| 6 | PASS | ×1 | 1 | 0 | 399 | 1.2 |
| 7 | PASS | — | 1 | 0 | 399 | 1.2 |
| 8 | PASS | ×1 | 1 | 0 | 399 | 1.2 |
| 9 | PASS | ×1 | 1 | 0 | 399 | 1.0 |
| 10 | PASS | ×1 | 1 | 0 | 399 | 1.1 |

### spider_student_advisor / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 5676 | 9.2 |
| 2 | PASS | ×1 | 21 | 3 | 7197 | 10.0 |
| 3 | PASS | ×1 | 17 | 2 | 5611 | 8.4 |
| 4 | PASS | ×1 | 17 | 2 | 5613 | 8.4 |
| 5 | PASS | ×1 | 21 | 3 | 7288 | 9.1 |
| 6 | PASS | ×1 | 17 | 2 | 5500 | 8.0 |
| 7 | PASS | ×1 | 17 | 2 | 5515 | 8.1 |
| 8 | PASS | ×1 | 17 | 2 | 5620 | 7.9 |
| 9 | PASS | ×1 | 17 | 2 | 5634 | 15.9 |
| 10 | PASS | ×1 | 17 | 2 | 5629 | 9.2 |

### spider_student_advisor / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 341 | 1.4 |
| 2 | PASS | — | 1 | 0 | 341 | 0.9 |
| 3 | PASS | ×1 | 1 | 0 | 341 | 1.5 |
| 4 | PASS | ×1 | 1 | 0 | 341 | 0.8 |
| 5 | PASS | — | 1 | 0 | 341 | 0.8 |
| 6 | PASS | ×1 | 1 | 0 | 341 | 1.1 |
| 7 | PASS | ×1 | 1 | 0 | 341 | 0.9 |
| 8 | PASS | ×1 | 1 | 0 | 341 | 1.2 |
| 9 | PASS | — | 1 | 0 | 341 | 0.7 |
| 10 | PASS | ×1 | 1 | 0 | 341 | 1.0 |

### toolbench_weather_pipeline / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 7427 | 11.1 |
| 2 | PASS | ×1 | 17 | 2 | 7747 | 12.5 |
| 3 | PASS | ×1 | 17 | 2 | 7583 | 10.7 |
| 4 | PASS | ×1 | 17 | 2 | 7432 | 9.8 |
| 5 | PASS | ×1 | 17 | 2 | 7388 | 9.6 |
| 6 | PASS | ×1 | 17 | 2 | 7552 | 10.5 |
| 7 | PASS | — | 13 | 1 | 5918 | 9.5 |
| 8 | PASS | ×1 | 21 | 3 | 9634 | 13.2 |
| 9 | PASS | ×1 | 21 | 3 | 9910 | 11.6 |
| 10 | PASS | ×1 | 17 | 2 | 7593 | 11.0 |

### toolbench_weather_pipeline / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 547 | 1.2 |
| 2 | PASS | — | 1 | 0 | 547 | 1.2 |
| 3 | PASS | ×1 | 1 | 0 | 547 | 1.1 |
| 4 | PASS | ×1 | 1 | 0 | 547 | 1.1 |
| 5 | PASS | — | 1 | 0 | 547 | 1.1 |
| 6 | PASS | ×1 | 1 | 0 | 547 | 1.2 |
| 7 | PASS | — | 1 | 0 | 547 | 1.5 |
| 8 | PASS | ×1 | 1 | 0 | 547 | 1.4 |
| 9 | PASS | — | 1 | 0 | 547 | 1.4 |
| 10 | PASS | — | 1 | 0 | 547 | 1.3 |

### humaneval_fib4 / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 11520 | 12.8 |
| 2 | PASS | ×1 | 21 | 3 | 11628 | 13.5 |
| 3 | PASS | ×1 | 21 | 3 | 11503 | 12.2 |
| 4 | PASS | ×1 | 21 | 3 | 11745 | 13.2 |
| 5 | PASS | ×1 | 17 | 2 | 8767 | 12.7 |
| 6 | PASS | ×1 | 21 | 3 | 11476 | 12.2 |
| 7 | PASS | ×1 | 21 | 3 | 11560 | 14.1 |
| 8 | PASS | ×1 | 17 | 2 | 8728 | 12.3 |
| 9 | PASS | ×1 | 21 | 3 | 11593 | 12.8 |
| 10 | PASS | ×1 | 21 | 3 | 11426 | 12.8 |

### humaneval_fib4 / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 707 | 1.9 |
| 2 | PASS | ×1 | 1 | 0 | 707 | 1.9 |
| 3 | PASS | ×1 | 1 | 0 | 669 | 1.6 |
| 4 | PASS | — | 1 | 0 | 707 | 2.0 |
| 5 | PASS | — | 1 | 0 | 669 | 1.6 |
| 6 | PASS | ×1 | 1 | 0 | 707 | 1.8 |
| 7 | PASS | ×1 | 1 | 0 | 707 | 1.8 |
| 8 | PASS | — | 1 | 0 | 696 | 2.0 |
| 9 | PASS | ×1 | 1 | 0 | 651 | 1.9 |
| 10 | PASS | ×1 | 1 | 0 | 707 | 2.1 |

### humaneval_derivative / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 9011 | 11.7 |
| 2 | PASS | ×1 | 21 | 3 | 9037 | 10.1 |
| 3 | PASS | ×1 | 21 | 3 | 8871 | 9.9 |
| 4 | PASS | ×1 | 21 | 3 | 9527 | 13.3 |
| 5 | PASS | ×1 | 21 | 3 | 8914 | 9.1 |
| 6 | PASS | ×1 | 21 | 3 | 9117 | 11.1 |
| 7 | PASS | ×1 | 21 | 3 | 8818 | 10.1 |
| 8 | PASS | ×1 | 21 | 3 | 8659 | 9.6 |
| 9 | PASS | ×1 | 21 | 3 | 9213 | 11.2 |
| 10 | PASS | ×1 | 21 | 3 | 9093 | 11.8 |

### humaneval_derivative / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 488 | 1.3 |
| 2 | PASS | ×1 | 1 | 0 | 488 | 1.2 |
| 3 | PASS | — | 1 | 0 | 488 | 0.9 |
| 4 | PASS | ×1 | 1 | 0 | 488 | 1.4 |
| 5 | PASS | ×1 | 1 | 0 | 488 | 1.0 |
| 6 | PASS | — | 1 | 0 | 488 | 1.0 |
| 7 | PASS | — | 1 | 0 | 488 | 1.2 |
| 8 | PASS | — | 1 | 0 | 488 | 1.0 |
| 9 | PASS | — | 1 | 0 | 595 | 1.4 |
| 10 | PASS | ×1 | 1 | 0 | 488 | 1.3 |

### humaneval_circular_shift / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 9788 | 12.0 |
| 2 | PASS | ×1 | 21 | 3 | 9844 | 10.2 |
| 3 | PASS | ×1 | 21 | 3 | 9428 | 12.4 |
| 4 | PASS | ×1 | 21 | 3 | 9381 | 13.4 |
| 5 | PASS | ×1 | 21 | 3 | 9698 | 15.0 |
| 6 | PASS | ×1 | 21 | 3 | 9428 | 12.1 |
| 7 | PASS | ×1 | 21 | 3 | 9387 | 11.7 |
| 8 | PASS | ×1 | 21 | 3 | 9826 | 12.2 |
| 9 | PASS | ×1 | 21 | 3 | 9921 | 13.2 |
| 10 | PASS | — | 17 | 2 | 7380 | 11.3 |

### humaneval_circular_shift / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 1237 | 7.4 |
| 2 | PASS | — | 1 | 0 | 536 | 1.4 |
| 3 | PASS | ×1 | 1 | 0 | 536 | 1.5 |
| 4 | PASS | ×1 | 1 | 0 | 1085 | 3.9 |
| 5 | PASS | ×1 | 1 | 0 | 536 | 1.2 |
| 6 | PASS | ×1 | 1 | 0 | 1161 | 4.2 |
| 7 | PASS | ×1 | 1 | 0 | 1197 | 4.3 |
| 8 | PASS | ×1 | 1 | 0 | 536 | 1.3 |
| 9 | PASS | — | 1 | 0 | 536 | 1.5 |
| 10 | PASS | — | 1 | 0 | 536 | 1.3 |

### spider_employee_manager / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 5922 | 7.6 |
| 2 | PASS | ×1 | 17 | 2 | 5979 | 8.0 |
| 3 | PASS | ×1 | 17 | 2 | 5922 | 7.3 |
| 4 | PASS | ×1 | 17 | 2 | 5893 | 8.0 |
| 5 | PASS | ×1 | 21 | 3 | 7556 | 8.9 |
| 6 | PASS | ×1 | 17 | 2 | 5963 | 7.3 |
| 7 | PASS | ×1 | 17 | 2 | 5897 | 8.1 |
| 8 | PASS | ×1 | 21 | 3 | 7664 | 8.5 |
| 9 | PASS | ×1 | 17 | 2 | 5979 | 8.3 |
| 10 | PASS | ×1 | 17 | 2 | 6034 | 8.2 |

### spider_employee_manager / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 405 | 0.8 |
| 2 | PASS | — | 1 | 0 | 405 | 1.0 |
| 3 | PASS | — | 1 | 0 | 406 | 1.0 |
| 4 | PASS | ×1 | 1 | 0 | 403 | 0.7 |
| 5 | PASS | ×1 | 1 | 0 | 403 | 1.0 |
| 6 | PASS | ×1 | 1 | 0 | 405 | 5.1 |
| 7 | PASS | ×1 | 1 | 0 | 403 | 0.9 |
| 8 | PASS | ×1 | 1 | 0 | 403 | 1.0 |
| 9 | PASS | ×1 | 1 | 0 | 405 | 1.0 |
| 10 | PASS | ×1 | 1 | 0 | 405 | 1.2 |

### spider_department_budget / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 7711 | 9.2 |
| 2 | PASS | ×1 | 17 | 2 | 6022 | 8.7 |
| 3 | PASS | ×1 | 21 | 3 | 7697 | 9.9 |
| 4 | PASS | ×1 | 17 | 2 | 5851 | 10.5 |
| 5 | PASS | ×1 | 17 | 2 | 5842 | 9.8 |
| 6 | PASS | ×1 | 21 | 3 | 7732 | 9.4 |
| 7 | PASS | ×1 | 21 | 3 | 7638 | 9.9 |
| 8 | PASS | ×1 | 21 | 3 | 7905 | 10.9 |
| 9 | PASS | ×1 | 21 | 3 | 7734 | 9.8 |
| 10 | PASS | ×1 | 21 | 3 | 7689 | 8.7 |

### spider_department_budget / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 367 | 1.0 |
| 2 | PASS | — | 1 | 0 | 367 | 1.1 |
| 3 | PASS | ×1 | 1 | 0 | 367 | 0.9 |
| 4 | PASS | — | 1 | 0 | 367 | 1.8 |
| 5 | PASS | — | 1 | 0 | 367 | 1.0 |
| 6 | PASS | ×1 | 1 | 0 | 367 | 1.3 |
| 7 | PASS | — | 1 | 0 | 367 | 1.4 |
| 8 | PASS | ×1 | 1 | 0 | 367 | 1.1 |
| 9 | PASS | ×1 | 1 | 0 | 367 | 1.0 |
| 10 | PASS | ×1 | 1 | 0 | 367 | 1.2 |

### spider_product_popularity / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 8318 | 9.9 |
| 2 | PASS | ×1 | 17 | 2 | 6515 | 9.5 |
| 3 | PASS | ×1 | 17 | 2 | 6346 | 9.4 |
| 4 | PASS | ×1 | 21 | 3 | 8209 | 10.3 |
| 5 | PASS | ×1 | 21 | 3 | 8198 | 11.5 |
| 6 | PASS | — | 17 | 2 | 6587 | 9.9 |
| 7 | PASS | ×1 | 21 | 3 | 8357 | 12.4 |
| 8 | PASS | ×1 | 21 | 3 | 8249 | 9.1 |
| 9 | PASS | ×1 | 17 | 2 | 6280 | 9.0 |
| 10 | PASS | ×1 | 21 | 3 | 8247 | 12.6 |

### spider_product_popularity / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 391 | 1.0 |
| 2 | PASS | — | 1 | 0 | 391 | 1.2 |
| 3 | PASS | ×1 | 1 | 0 | 391 | 0.9 |
| 4 | PASS | ×1 | 1 | 0 | 391 | 0.9 |
| 5 | PASS | ×1 | 1 | 0 | 391 | 1.1 |
| 6 | PASS | — | 1 | 0 | 391 | 1.1 |
| 7 | PASS | ×1 | 1 | 0 | 391 | 1.4 |
| 8 | PASS | ×1 | 1 | 0 | 391 | 1.0 |
| 9 | PASS | — | 1 | 0 | 391 | 0.9 |
| 10 | PASS | ×1 | 1 | 0 | 391 | 2.7 |

## Failures

**humaneval_has_close_elements / MCP**
- trial 1: ORACLE_FAIL [noise×1]
- trial 2: ORACLE_FAIL [noise×1]
- trial 3: ORACLE_FAIL [noise×1]
- trial 4: ORACLE_FAIL [noise×1]

**humaneval_sort_third / MCP**
- trial 1: ORACLE_FAIL [noise×1]
- trial 2: ORACLE_FAIL [noise×1]
- trial 3: ORACLE_FAIL [noise×1]
- trial 5: ORACLE_FAIL [noise×1]
- trial 6: ORACLE_FAIL [noise×1]
- trial 8: ORACLE_FAIL [noise×1]
- trial 10: ORACLE_FAIL [noise×1]

**spider_concert_hall / MCP**
- trial 1: ORACLE_FAIL [noise×1]
- trial 5: ORACLE_FAIL [noise×1]
- trial 6: ORACLE_FAIL [noise×1]
- trial 8: ORACLE_FAIL [noise×1]
- trial 9: ORACLE_FAIL [noise×1]
- trial 10: ORACLE_FAIL [noise×1]

**spider_student_advisor / MCP**
- trial 3: ORACLE_FAIL [noise×1]
- trial 4: ORACLE_FAIL [noise×1]
- trial 6: ORACLE_FAIL [noise×1]
- trial 7: ORACLE_FAIL [noise×1]
- trial 8: ORACLE_FAIL [noise×1]
- trial 10: ORACLE_FAIL [noise×1]

**toolbench_weather_pipeline / MCP**
- trial 1: ORACLE_FAIL [noise×1]
- trial 3: ORACLE_FAIL [noise×1]
- trial 4: ORACLE_FAIL [noise×1]
- trial 6: ORACLE_FAIL [noise×1]
- trial 8: ORACLE_FAIL [noise×1]

**humaneval_fib4 / MCP**
- trial 1: ORACLE_FAIL [noise×1]
- trial 2: ORACLE_FAIL [noise×1]
- trial 3: ORACLE_FAIL [noise×1]
- trial 6: ORACLE_FAIL [noise×1]
- trial 7: ORACLE_FAIL [noise×1]
- trial 9: ORACLE_FAIL [noise×1]
- trial 10: ORACLE_FAIL [noise×1]

**humaneval_derivative / MCP**
- trial 1: ORACLE_FAIL [noise×1]
- trial 2: ORACLE_FAIL [noise×1]
- trial 4: ORACLE_FAIL [noise×1]
- trial 5: ORACLE_FAIL [noise×1]
- trial 10: ORACLE_FAIL [noise×1]

**humaneval_circular_shift / MCP**
- trial 1: ORACLE_FAIL [noise×1]
- trial 3: ORACLE_FAIL [noise×1]
- trial 4: ORACLE_FAIL [noise×1]
- trial 5: ORACLE_FAIL [noise×1]
- trial 6: ORACLE_FAIL [noise×1]
- trial 7: ORACLE_FAIL [noise×1]
- trial 8: ORACLE_FAIL [noise×1]

**spider_employee_manager / MCP**
- trial 4: ORACLE_FAIL [noise×1]
- trial 5: ORACLE_FAIL [noise×1]
- trial 6: ORACLE_FAIL [noise×1]
- trial 7: ORACLE_FAIL [noise×1]
- trial 8: ORACLE_FAIL [noise×1]
- trial 9: ORACLE_FAIL [noise×1]
- trial 10: ORACLE_FAIL [noise×1]

**spider_department_budget / MCP**
- trial 1: ORACLE_FAIL [noise×1]
- trial 3: ORACLE_FAIL [noise×1]
- trial 6: ORACLE_FAIL [noise×1]
- trial 8: ORACLE_FAIL [noise×1]
- trial 9: ORACLE_FAIL [noise×1]
- trial 10: ORACLE_FAIL [noise×1]

**spider_product_popularity / MCP**
- trial 3: ORACLE_FAIL [noise×1]
- trial 4: ORACLE_FAIL [noise×1]
- trial 5: ORACLE_FAIL [noise×1]
- trial 7: ORACLE_FAIL [noise×1]
- trial 8: ORACLE_FAIL [noise×1]
- trial 10: ORACLE_FAIL [noise×1]

