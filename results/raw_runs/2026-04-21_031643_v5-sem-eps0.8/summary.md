# Benchmark Run: 2026-04-21_031643_v5-sem-eps0.8

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-21_031643_v5-sem-eps0.8` |
| Date / Time | 2026-04-21 03:16:43 |
| Label | v5-sem-eps0.8 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 10 |
| Noise rate (ε) | 0.8 |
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
| `humaneval_sort_third` | 1.00 | 0.20 | +0.80 | **ACP** |
| `spider_concert_hall` | 1.00 | 0.20 | +0.80 | **ACP** |
| `spider_student_advisor` | 1.00 | 0.10 | +0.90 | **ACP** |
| `toolbench_weather_pipeline` | 1.00 | 0.20 | +0.80 | **ACP** |
| `humaneval_fib4` | 1.00 | 0.20 | +0.80 | **ACP** |
| `humaneval_derivative` | 1.00 | 0.10 | +0.90 | **ACP** |
| `humaneval_circular_shift` | 1.00 | 0.30 | +0.70 | **ACP** |
| `spider_employee_manager` | 1.00 | 0.10 | +0.90 | **ACP** |
| `spider_department_budget` | 1.00 | 0.20 | +0.80 | **ACP** |
| `spider_product_popularity` | 1.00 | 0.20 | +0.80 | **ACP** |
| **Mean** | **1.00** | **0.16** | **+0.84** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 10 | 10 | 0 | 1.00 | — |
| `humaneval_has_close_elements` | MCP | 10 | 10 | 0 | 1.00 | — |
| `humaneval_sort_third` | ACP | 10 | 10 | 0 | 1.00 | — |
| `humaneval_sort_third` | MCP | 10 | 8 | 2 | 1.00 | 1.00 |
| `spider_concert_hall` | ACP | 10 | 10 | 0 | 1.00 | — |
| `spider_concert_hall` | MCP | 10 | 8 | 2 | 1.00 | 1.00 |
| `spider_student_advisor` | ACP | 10 | 9 | 1 | 1.00 | 1.00 |
| `spider_student_advisor` | MCP | 10 | 9 | 1 | 1.00 | 1.00 |
| `toolbench_weather_pipeline` | ACP | 10 | 10 | 0 | 1.00 | — |
| `toolbench_weather_pipeline` | MCP | 10 | 8 | 2 | 1.00 | 1.00 |
| `humaneval_fib4` | ACP | 10 | 10 | 0 | 1.00 | — |
| `humaneval_fib4` | MCP | 10 | 8 | 2 | 1.00 | 1.00 |
| `humaneval_derivative` | ACP | 10 | 10 | 0 | 1.00 | — |
| `humaneval_derivative` | MCP | 10 | 9 | 1 | 1.00 | 1.00 |
| `humaneval_circular_shift` | ACP | 10 | 10 | 0 | 1.00 | — |
| `humaneval_circular_shift` | MCP | 10 | 7 | 3 | 1.00 | 1.00 |
| `spider_employee_manager` | ACP | 10 | 10 | 0 | 1.00 | — |
| `spider_employee_manager` | MCP | 10 | 9 | 1 | 1.00 | 1.00 |
| `spider_department_budget` | ACP | 10 | 10 | 0 | 1.00 | — |
| `spider_department_budget` | MCP | 10 | 8 | 2 | 1.00 | 1.00 |
| `spider_product_popularity` | ACP | 10 | 10 | 0 | 1.00 | — |
| `spider_product_popularity` | MCP | 10 | 8 | 2 | 1.00 | 1.00 |

## Confusion Matrix

**TP** = committed + oracle passed  **FP** = committed + oracle failed (wrong answer committed — critical MCP risk)  **FN** = aborted + oracle would pass last output (Strictness Tax)  **TN** = aborted + oracle also fails (correct abort)

| Scenario | Protocol | TP | FP | FN | TN | Precision | Recall | FP Rate |
|---|---|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_has_close_elements` | MCP | 0 | 10 | 0 | 0 | 0.00 | — | 1.00 |
| `humaneval_sort_third` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_sort_third` | MCP | 2 | 8 | 0 | 0 | 0.20 | 1.00 | 0.80 |
| `spider_concert_hall` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_concert_hall` | MCP | 2 | 8 | 0 | 0 | 0.20 | 1.00 | 0.80 |
| `spider_student_advisor` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_student_advisor` | MCP | 1 | 9 | 0 | 0 | 0.10 | 1.00 | 0.90 |
| `toolbench_weather_pipeline` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `toolbench_weather_pipeline` | MCP | 2 | 8 | 0 | 0 | 0.20 | 1.00 | 0.80 |
| `humaneval_fib4` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_fib4` | MCP | 2 | 8 | 0 | 0 | 0.20 | 1.00 | 0.80 |
| `humaneval_derivative` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_derivative` | MCP | 1 | 9 | 0 | 0 | 0.10 | 1.00 | 0.90 |
| `humaneval_circular_shift` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_circular_shift` | MCP | 3 | 7 | 0 | 0 | 0.30 | 1.00 | 0.70 |
| `spider_employee_manager` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_employee_manager` | MCP | 1 | 9 | 0 | 0 | 0.10 | 1.00 | 0.90 |
| `spider_department_budget` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_department_budget` | MCP | 2 | 8 | 0 | 0 | 0.20 | 1.00 | 0.80 |
| `spider_product_popularity` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_product_popularity` | MCP | 2 | 8 | 0 | 0 | 0.20 | 1.00 | 0.80 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 1.00 | 21.0 | 3.0 | 3.0 | 8932 | 11.5 |
| `humaneval_has_close_elements` | MCP | 0.00 | 1.0 | 0.0 | — | 472 | 1.2 |
| `humaneval_sort_third` | ACP | 1.00 | 21.0 | 3.0 | 3.0 | 10014 | 11.6 |
| `humaneval_sort_third` | MCP | 0.20 | 1.0 | 0.0 | — | 568 | 1.8 |
| `spider_concert_hall` | ACP | 1.00 | 20.2 | 2.8 | 2.8 | 7695 | 10.8 |
| `spider_concert_hall` | MCP | 0.20 | 1.0 | 0.0 | — | 399 | 1.3 |
| `spider_student_advisor` | ACP | 1.00 | 16.6 | 1.9 | 1.9 | 5461 | 8.4 |
| `spider_student_advisor` | MCP | 0.10 | 1.0 | 0.0 | — | 341 | 1.3 |
| `toolbench_weather_pipeline` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 7529 | 10.7 |
| `toolbench_weather_pipeline` | MCP | 0.20 | 1.0 | 0.0 | — | 547 | 1.4 |
| `humaneval_fib4` | ACP | 1.00 | 20.2 | 2.8 | 2.8 | 11021 | 13.3 |
| `humaneval_fib4` | MCP | 0.20 | 1.0 | 0.0 | — | 696 | 1.9 |
| `humaneval_derivative` | ACP | 1.00 | 20.6 | 2.9 | 2.9 | 8928 | 13.3 |
| `humaneval_derivative` | MCP | 0.10 | 1.0 | 0.0 | — | 488 | 1.4 |
| `humaneval_circular_shift` | ACP | 1.00 | 21.0 | 3.0 | 3.0 | 9704 | 12.1 |
| `humaneval_circular_shift` | MCP | 0.30 | 1.0 | 0.0 | — | 858 | 3.1 |
| `spider_employee_manager` | ACP | 1.00 | 18.2 | 2.3 | 2.3 | 6443 | 8.9 |
| `spider_employee_manager` | MCP | 0.10 | 1.0 | 0.0 | — | 404 | 1.2 |
| `spider_department_budget` | ACP | 1.00 | 20.2 | 2.8 | 2.8 | 7372 | 9.7 |
| `spider_department_budget` | MCP | 0.20 | 1.0 | 0.0 | — | 367 | 1.1 |
| `spider_product_popularity` | ACP | 1.00 | 19.4 | 2.6 | 2.6 | 7440 | 11.2 |
| `spider_product_popularity` | MCP | 0.20 | 1.0 | 0.0 | — | 391 | 1.1 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `humaneval_has_close_elements` | 8932 | 472 | 0.1× |
| `humaneval_sort_third` | 10014 | 568 | 0.1× |
| `spider_concert_hall` | 7695 | 399 | 0.1× |
| `spider_student_advisor` | 5461 | 341 | 0.1× |
| `toolbench_weather_pipeline` | 7529 | 547 | 0.1× |
| `humaneval_fib4` | 11021 | 696 | 0.1× |
| `humaneval_derivative` | 8928 | 488 | 0.1× |
| `humaneval_circular_shift` | 9704 | 858 | 0.1× |
| `spider_employee_manager` | 6443 | 404 | 0.1× |
| `spider_department_budget` | 7372 | 367 | 0.0× |
| `spider_product_popularity` | 7440 | 391 | 0.1× |
| **Mean** | **8231** | **503** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### humaneval_has_close_elements / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 9381 | 11.5 |
| 2 | PASS | ×1 | 21 | 3 | 8791 | 11.2 |
| 3 | PASS | ×1 | 21 | 3 | 9529 | 14.0 |
| 4 | PASS | ×1 | 21 | 3 | 8779 | 9.6 |
| 5 | PASS | ×1 | 21 | 3 | 8828 | 9.7 |
| 6 | PASS | ×1 | 21 | 3 | 8852 | 9.6 |
| 7 | PASS | ×1 | 21 | 3 | 8784 | 10.5 |
| 8 | PASS | ×1 | 21 | 3 | 8786 | 10.1 |
| 9 | PASS | ×1 | 21 | 3 | 8819 | 11.5 |
| 10 | PASS | ×1 | 21 | 3 | 8774 | 17.1 |

### humaneval_has_close_elements / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 472 | 1.2 |
| 2 | PASS | ×1 | 1 | 0 | 472 | 1.0 |
| 3 | PASS | ×1 | 1 | 0 | 472 | 1.0 |
| 4 | PASS | ×1 | 1 | 0 | 472 | 1.5 |
| 5 | PASS | ×1 | 1 | 0 | 472 | 1.1 |
| 6 | PASS | ×1 | 1 | 0 | 472 | 1.0 |
| 7 | PASS | ×1 | 1 | 0 | 472 | 1.4 |
| 8 | PASS | ×1 | 1 | 0 | 472 | 1.1 |
| 9 | PASS | ×1 | 1 | 0 | 472 | 1.2 |
| 10 | PASS | ×1 | 1 | 0 | 472 | 1.3 |

### humaneval_sort_third / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 9759 | 12.9 |
| 2 | PASS | ×1 | 21 | 3 | 10136 | 12.3 |
| 3 | PASS | ×1 | 21 | 3 | 10368 | 11.0 |
| 4 | PASS | ×1 | 21 | 3 | 10114 | 15.9 |
| 5 | PASS | ×1 | 21 | 3 | 10180 | 10.4 |
| 6 | PASS | ×1 | 21 | 3 | 9784 | 10.0 |
| 7 | PASS | ×1 | 21 | 3 | 10308 | 11.2 |
| 8 | PASS | ×1 | 21 | 3 | 10334 | 11.3 |
| 9 | PASS | ×1 | 21 | 3 | 9207 | 9.9 |
| 10 | PASS | ×1 | 21 | 3 | 9953 | 10.7 |

### humaneval_sort_third / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 569 | 1.9 |
| 2 | PASS | ×1 | 1 | 0 | 567 | 1.7 |
| 3 | PASS | ×1 | 1 | 0 | 567 | 1.6 |
| 4 | PASS | — | 1 | 0 | 566 | 2.6 |
| 5 | PASS | ×1 | 1 | 0 | 577 | 1.7 |
| 6 | PASS | ×1 | 1 | 0 | 566 | 1.6 |
| 7 | PASS | ×1 | 1 | 0 | 571 | 1.8 |
| 8 | PASS | — | 1 | 0 | 566 | 1.6 |
| 9 | PASS | ×1 | 1 | 0 | 551 | 1.7 |
| 10 | PASS | ×1 | 1 | 0 | 577 | 1.6 |

### spider_concert_hall / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 8120 | 12.1 |
| 2 | PASS | ×1 | 21 | 3 | 8021 | 14.3 |
| 3 | PASS | ×1 | 17 | 2 | 6197 | 10.9 |
| 4 | PASS | ×1 | 21 | 3 | 8087 | 9.7 |
| 5 | PASS | ×1 | 21 | 3 | 8054 | 9.7 |
| 6 | PASS | ×1 | 21 | 3 | 7956 | 9.6 |
| 7 | PASS | ×1 | 21 | 3 | 7985 | 10.3 |
| 8 | PASS | ×1 | 21 | 3 | 8182 | 10.5 |
| 9 | PASS | ×1 | 17 | 2 | 6163 | 8.7 |
| 10 | PASS | ×1 | 21 | 3 | 8189 | 12.5 |

### spider_concert_hall / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 399 | 1.2 |
| 2 | PASS | ×1 | 1 | 0 | 399 | 1.0 |
| 3 | PASS | — | 1 | 0 | 399 | 1.4 |
| 4 | PASS | ×1 | 1 | 0 | 399 | 0.9 |
| 5 | PASS | ×1 | 1 | 0 | 399 | 1.1 |
| 6 | PASS | ×1 | 1 | 0 | 399 | 1.1 |
| 7 | PASS | ×1 | 1 | 0 | 399 | 1.0 |
| 8 | PASS | ×1 | 1 | 0 | 399 | 3.0 |
| 9 | PASS | — | 1 | 0 | 399 | 1.2 |
| 10 | PASS | ×1 | 1 | 0 | 399 | 1.2 |

### spider_student_advisor / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 5500 | 8.5 |
| 2 | PASS | ×1 | 17 | 2 | 5634 | 8.2 |
| 3 | PASS | ×1 | 17 | 2 | 5686 | 8.5 |
| 4 | PASS | — | 13 | 1 | 4181 | 7.0 |
| 5 | PASS | ×1 | 17 | 2 | 5567 | 8.1 |
| 6 | PASS | ×1 | 17 | 2 | 5475 | 8.0 |
| 7 | PASS | ×1 | 17 | 2 | 5688 | 9.0 |
| 8 | PASS | ×1 | 17 | 2 | 5640 | 10.1 |
| 9 | PASS | ×1 | 17 | 2 | 5640 | 8.9 |
| 10 | PASS | ×1 | 17 | 2 | 5599 | 7.8 |

### spider_student_advisor / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 341 | 0.8 |
| 2 | PASS | ×1 | 1 | 0 | 341 | 1.1 |
| 3 | PASS | ×1 | 1 | 0 | 341 | 1.1 |
| 4 | PASS | — | 1 | 0 | 341 | 3.4 |
| 5 | PASS | ×1 | 1 | 0 | 341 | 0.7 |
| 6 | PASS | ×1 | 1 | 0 | 341 | 0.9 |
| 7 | PASS | ×1 | 1 | 0 | 341 | 1.0 |
| 8 | PASS | ×1 | 1 | 0 | 341 | 1.0 |
| 9 | PASS | ×1 | 1 | 0 | 341 | 2.1 |
| 10 | PASS | ×1 | 1 | 0 | 341 | 0.9 |

### toolbench_weather_pipeline / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 7626 | 10.5 |
| 2 | PASS | ×1 | 17 | 2 | 7381 | 11.7 |
| 3 | PASS | ×1 | 17 | 2 | 7598 | 10.2 |
| 4 | PASS | ×1 | 17 | 2 | 7620 | 11.2 |
| 5 | PASS | ×1 | 17 | 2 | 7455 | 9.8 |
| 6 | PASS | ×1 | 17 | 2 | 7491 | 9.7 |
| 7 | PASS | ×1 | 17 | 2 | 7594 | 11.9 |
| 8 | PASS | ×1 | 17 | 2 | 7557 | 10.3 |
| 9 | PASS | ×1 | 17 | 2 | 7439 | 9.8 |
| 10 | PASS | ×1 | 17 | 2 | 7526 | 12.2 |

### toolbench_weather_pipeline / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 547 | 1.2 |
| 2 | PASS | ×1 | 1 | 0 | 547 | 1.1 |
| 3 | PASS | ×1 | 1 | 0 | 547 | 1.2 |
| 4 | PASS | ×1 | 1 | 0 | 547 | 1.4 |
| 5 | PASS | ×1 | 1 | 0 | 545 | 1.3 |
| 6 | PASS | ×1 | 1 | 0 | 547 | 1.3 |
| 7 | PASS | — | 1 | 0 | 547 | 1.5 |
| 8 | PASS | ×1 | 1 | 0 | 547 | 1.2 |
| 9 | PASS | ×1 | 1 | 0 | 547 | 2.2 |
| 10 | PASS | ×1 | 1 | 0 | 547 | 1.3 |

### humaneval_fib4 / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 11571 | 13.0 |
| 2 | PASS | ×1 | 21 | 3 | 11543 | 11.9 |
| 3 | PASS | ×1 | 21 | 3 | 11591 | 14.8 |
| 4 | PASS | ×1 | 21 | 3 | 11673 | 13.2 |
| 5 | PASS | ×1 | 17 | 2 | 8777 | 13.9 |
| 6 | PASS | ×1 | 21 | 3 | 11504 | 15.2 |
| 7 | PASS | ×1 | 21 | 3 | 11561 | 13.1 |
| 8 | PASS | ×1 | 21 | 3 | 11639 | 13.5 |
| 9 | PASS | ×1 | 21 | 3 | 11590 | 13.1 |
| 10 | PASS | ×1 | 17 | 2 | 8761 | 11.8 |

### humaneval_fib4 / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 707 | 2.0 |
| 2 | PASS | ×1 | 1 | 0 | 724 | 1.8 |
| 3 | PASS | ×1 | 1 | 0 | 651 | 1.5 |
| 4 | PASS | ×1 | 1 | 0 | 669 | 1.7 |
| 5 | PASS | — | 1 | 0 | 696 | 1.7 |
| 6 | PASS | ×1 | 1 | 0 | 721 | 2.4 |
| 7 | PASS | ×1 | 1 | 0 | 724 | 1.9 |
| 8 | PASS | ×1 | 1 | 0 | 651 | 1.7 |
| 9 | PASS | ×1 | 1 | 0 | 707 | 2.8 |
| 10 | PASS | — | 1 | 0 | 707 | 1.8 |

### humaneval_derivative / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 8918 | 11.3 |
| 2 | PASS | ×1 | 21 | 3 | 9471 | 12.1 |
| 3 | PASS | ×1 | 21 | 3 | 8931 | 11.7 |
| 4 | PASS | ×1 | 21 | 3 | 8964 | 21.2 |
| 5 | PASS | ×1 | 21 | 3 | 9523 | 16.1 |
| 6 | PASS | ×1 | 21 | 3 | 9277 | 16.1 |
| 7 | PASS | ×1 | 17 | 2 | 6881 | 9.5 |
| 8 | PASS | ×1 | 21 | 3 | 9514 | 11.6 |
| 9 | PASS | ×1 | 21 | 3 | 8822 | 9.7 |
| 10 | PASS | ×1 | 21 | 3 | 8976 | 13.4 |

### humaneval_derivative / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 488 | 2.8 |
| 2 | PASS | ×1 | 1 | 0 | 488 | 1.1 |
| 3 | PASS | ×1 | 1 | 0 | 488 | 1.1 |
| 4 | PASS | ×1 | 1 | 0 | 488 | 1.4 |
| 5 | PASS | ×1 | 1 | 0 | 488 | 1.0 |
| 6 | PASS | ×1 | 1 | 0 | 488 | 1.1 |
| 7 | PASS | — | 1 | 0 | 488 | 1.1 |
| 8 | PASS | ×1 | 1 | 0 | 488 | 1.6 |
| 9 | PASS | ×1 | 1 | 0 | 488 | 1.1 |
| 10 | PASS | ×1 | 1 | 0 | 488 | 1.2 |

### humaneval_circular_shift / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 9969 | 14.0 |
| 2 | PASS | ×1 | 21 | 3 | 9564 | 11.6 |
| 3 | PASS | ×1 | 21 | 3 | 9703 | 12.4 |
| 4 | PASS | ×1 | 21 | 3 | 9401 | 11.2 |
| 5 | PASS | ×1 | 21 | 3 | 9438 | 11.4 |
| 6 | PASS | ×1 | 21 | 3 | 9695 | 14.0 |
| 7 | PASS | ×1 | 21 | 3 | 9713 | 11.3 |
| 8 | PASS | ×1 | 21 | 3 | 9809 | 11.0 |
| 9 | PASS | ×1 | 21 | 3 | 9840 | 12.6 |
| 10 | PASS | ×1 | 21 | 3 | 9906 | 11.7 |

### humaneval_circular_shift / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 1216 | 4.5 |
| 2 | PASS | ×1 | 1 | 0 | 536 | 1.3 |
| 3 | PASS | ×1 | 1 | 0 | 536 | 1.2 |
| 4 | PASS | ×1 | 1 | 0 | 1258 | 5.7 |
| 5 | PASS | ×1 | 1 | 0 | 536 | 1.2 |
| 6 | PASS | — | 1 | 0 | 1075 | 3.9 |
| 7 | PASS | ×1 | 1 | 0 | 536 | 1.2 |
| 8 | PASS | ×1 | 1 | 0 | 1092 | 4.0 |
| 9 | PASS | ×1 | 1 | 0 | 536 | 2.0 |
| 10 | PASS | — | 1 | 0 | 1260 | 6.1 |

### spider_employee_manager / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 5884 | 7.6 |
| 2 | PASS | ×1 | 21 | 3 | 7647 | 9.6 |
| 3 | PASS | ×1 | 17 | 2 | 6127 | 9.2 |
| 4 | PASS | ×1 | 21 | 3 | 7629 | 9.2 |
| 5 | PASS | ×1 | 17 | 2 | 5886 | 8.3 |
| 6 | PASS | ×1 | 17 | 2 | 5858 | 10.0 |
| 7 | PASS | ×1 | 17 | 2 | 5885 | 7.4 |
| 8 | PASS | ×1 | 21 | 3 | 7690 | 10.8 |
| 9 | PASS | ×1 | 17 | 2 | 5970 | 8.2 |
| 10 | PASS | ×1 | 17 | 2 | 5856 | 8.7 |

### spider_employee_manager / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 403 | 0.8 |
| 2 | PASS | ×1 | 1 | 0 | 403 | 2.5 |
| 3 | PASS | ×1 | 1 | 0 | 403 | 0.9 |
| 4 | PASS | ×1 | 1 | 0 | 405 | 0.8 |
| 5 | PASS | — | 1 | 0 | 405 | 1.0 |
| 6 | PASS | ×1 | 1 | 0 | 405 | 0.9 |
| 7 | PASS | ×1 | 1 | 0 | 403 | 0.8 |
| 8 | PASS | ×1 | 1 | 0 | 405 | 2.4 |
| 9 | PASS | ×1 | 1 | 0 | 405 | 1.1 |
| 10 | PASS | ×1 | 1 | 0 | 405 | 1.0 |

### spider_department_budget / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 7710 | 9.0 |
| 2 | PASS | ×1 | 21 | 3 | 7816 | 10.9 |
| 3 | PASS | ×1 | 21 | 3 | 7825 | 9.6 |
| 4 | PASS | ×1 | 21 | 3 | 7711 | 9.4 |
| 5 | PASS | ×1 | 21 | 3 | 7703 | 9.3 |
| 6 | PASS | ×1 | 21 | 3 | 7786 | 11.3 |
| 7 | PASS | ×1 | 21 | 3 | 7674 | 9.7 |
| 8 | PASS | ×1 | 17 | 2 | 5921 | 8.9 |
| 9 | PASS | ×1 | 21 | 3 | 7693 | 9.1 |
| 10 | PASS | ×1 | 17 | 2 | 5879 | 10.1 |

### spider_department_budget / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 367 | 1.0 |
| 2 | PASS | ×1 | 1 | 0 | 367 | 1.4 |
| 3 | PASS | ×1 | 1 | 0 | 367 | 0.9 |
| 4 | PASS | ×1 | 1 | 0 | 367 | 1.4 |
| 5 | PASS | ×1 | 1 | 0 | 367 | 1.1 |
| 6 | PASS | ×1 | 1 | 0 | 367 | 0.8 |
| 7 | PASS | ×1 | 1 | 0 | 367 | 1.5 |
| 8 | PASS | — | 1 | 0 | 367 | 0.9 |
| 9 | PASS | ×1 | 1 | 0 | 367 | 1.0 |
| 10 | PASS | — | 1 | 0 | 367 | 0.9 |

### spider_product_popularity / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 8346 | 10.6 |
| 2 | PASS | ×1 | 17 | 2 | 6486 | 9.9 |
| 3 | PASS | ×1 | 21 | 3 | 8179 | 10.8 |
| 4 | PASS | ×1 | 17 | 2 | 6430 | 11.3 |
| 5 | PASS | ×1 | 21 | 3 | 8143 | 15.3 |
| 6 | PASS | ×1 | 17 | 2 | 6237 | 10.7 |
| 7 | PASS | ×1 | 21 | 3 | 8174 | 10.3 |
| 8 | PASS | ×1 | 21 | 3 | 8116 | 10.3 |
| 9 | PASS | ×1 | 21 | 3 | 8082 | 10.4 |
| 10 | PASS | ×1 | 17 | 2 | 6204 | 12.4 |

### spider_product_popularity / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 391 | 1.4 |
| 2 | PASS | — | 1 | 0 | 391 | 1.1 |
| 3 | PASS | ×1 | 1 | 0 | 391 | 1.0 |
| 4 | PASS | — | 1 | 0 | 391 | 0.8 |
| 5 | PASS | ×1 | 1 | 0 | 391 | 1.1 |
| 6 | PASS | ×1 | 1 | 0 | 391 | 1.2 |
| 7 | PASS | ×1 | 1 | 0 | 391 | 1.1 |
| 8 | PASS | ×1 | 1 | 0 | 391 | 1.1 |
| 9 | PASS | ×1 | 1 | 0 | 391 | 0.8 |
| 10 | PASS | ×1 | 1 | 0 | 391 | 1.8 |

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

**humaneval_sort_third / MCP**
- trial 1: ORACLE_FAIL [noise×1]
- trial 2: ORACLE_FAIL [noise×1]
- trial 3: ORACLE_FAIL [noise×1]
- trial 5: ORACLE_FAIL [noise×1]
- trial 6: ORACLE_FAIL [noise×1]
- trial 7: ORACLE_FAIL [noise×1]
- trial 9: ORACLE_FAIL [noise×1]
- trial 10: ORACLE_FAIL [noise×1]

**spider_concert_hall / MCP**
- trial 1: ORACLE_FAIL [noise×1]
- trial 2: ORACLE_FAIL [noise×1]
- trial 4: ORACLE_FAIL [noise×1]
- trial 5: ORACLE_FAIL [noise×1]
- trial 6: ORACLE_FAIL [noise×1]
- trial 7: ORACLE_FAIL [noise×1]
- trial 8: ORACLE_FAIL [noise×1]
- trial 10: ORACLE_FAIL [noise×1]

**spider_student_advisor / MCP**
- trial 1: ORACLE_FAIL [noise×1]
- trial 2: ORACLE_FAIL [noise×1]
- trial 3: ORACLE_FAIL [noise×1]
- trial 5: ORACLE_FAIL [noise×1]
- trial 6: ORACLE_FAIL [noise×1]
- trial 7: ORACLE_FAIL [noise×1]
- trial 8: ORACLE_FAIL [noise×1]
- trial 9: ORACLE_FAIL [noise×1]
- trial 10: ORACLE_FAIL [noise×1]

**toolbench_weather_pipeline / MCP**
- trial 2: ORACLE_FAIL [noise×1]
- trial 3: ORACLE_FAIL [noise×1]
- trial 4: ORACLE_FAIL [noise×1]
- trial 5: ORACLE_FAIL [noise×1]
- trial 6: ORACLE_FAIL [noise×1]
- trial 8: ORACLE_FAIL [noise×1]
- trial 9: ORACLE_FAIL [noise×1]
- trial 10: ORACLE_FAIL [noise×1]

**humaneval_fib4 / MCP**
- trial 1: ORACLE_FAIL [noise×1]
- trial 2: ORACLE_FAIL [noise×1]
- trial 3: ORACLE_FAIL [noise×1]
- trial 4: ORACLE_FAIL [noise×1]
- trial 6: ORACLE_FAIL [noise×1]
- trial 7: ORACLE_FAIL [noise×1]
- trial 8: ORACLE_FAIL [noise×1]
- trial 9: ORACLE_FAIL [noise×1]

**humaneval_derivative / MCP**
- trial 1: ORACLE_FAIL [noise×1]
- trial 2: ORACLE_FAIL [noise×1]
- trial 3: ORACLE_FAIL [noise×1]
- trial 4: ORACLE_FAIL [noise×1]
- trial 5: ORACLE_FAIL [noise×1]
- trial 6: ORACLE_FAIL [noise×1]
- trial 8: ORACLE_FAIL [noise×1]
- trial 9: ORACLE_FAIL [noise×1]
- trial 10: ORACLE_FAIL [noise×1]

**humaneval_circular_shift / MCP**
- trial 2: ORACLE_FAIL [noise×1]
- trial 3: ORACLE_FAIL [noise×1]
- trial 4: ORACLE_FAIL [noise×1]
- trial 5: ORACLE_FAIL [noise×1]
- trial 7: ORACLE_FAIL [noise×1]
- trial 8: ORACLE_FAIL [noise×1]
- trial 9: ORACLE_FAIL [noise×1]

**spider_employee_manager / MCP**
- trial 1: ORACLE_FAIL [noise×1]
- trial 2: ORACLE_FAIL [noise×1]
- trial 3: ORACLE_FAIL [noise×1]
- trial 4: ORACLE_FAIL [noise×1]
- trial 6: ORACLE_FAIL [noise×1]
- trial 7: ORACLE_FAIL [noise×1]
- trial 8: ORACLE_FAIL [noise×1]
- trial 9: ORACLE_FAIL [noise×1]
- trial 10: ORACLE_FAIL [noise×1]

**spider_department_budget / MCP**
- trial 1: ORACLE_FAIL [noise×1]
- trial 2: ORACLE_FAIL [noise×1]
- trial 3: ORACLE_FAIL [noise×1]
- trial 4: ORACLE_FAIL [noise×1]
- trial 5: ORACLE_FAIL [noise×1]
- trial 6: ORACLE_FAIL [noise×1]
- trial 7: ORACLE_FAIL [noise×1]
- trial 9: ORACLE_FAIL [noise×1]

**spider_product_popularity / MCP**
- trial 1: ORACLE_FAIL [noise×1]
- trial 3: ORACLE_FAIL [noise×1]
- trial 5: ORACLE_FAIL [noise×1]
- trial 6: ORACLE_FAIL [noise×1]
- trial 7: ORACLE_FAIL [noise×1]
- trial 8: ORACLE_FAIL [noise×1]
- trial 9: ORACLE_FAIL [noise×1]
- trial 10: ORACLE_FAIL [noise×1]

