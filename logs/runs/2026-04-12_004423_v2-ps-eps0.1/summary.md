# Benchmark Run: 2026-04-12_004423_v2-ps-eps0.1

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-12_004423_v2-ps-eps0.1` |
| Date / Time | 2026-04-12 00:44:23 |
| Label | v2-ps-eps0.1 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 10 |
| Noise rate (ε) | 0.1 |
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
| `humaneval_has_close_elements` | ACP | 10 | 3 | 7 | 1.00 | 1.00 |
| `humaneval_has_close_elements` | MCP | 10 | 2 | 8 | 1.00 | 1.00 |
| `humaneval_sort_third` | ACP | 10 | 5 | 5 | 1.00 | 1.00 |
| `humaneval_sort_third` | MCP | 10 | 1 | 9 | 1.00 | 1.00 |
| `spider_concert_hall` | ACP | 10 | 1 | 9 | 1.00 | 1.00 |
| `spider_concert_hall` | MCP | 10 | 0 | 10 | — | 1.00 |
| `spider_student_advisor` | ACP | 10 | 1 | 9 | 1.00 | 1.00 |
| `spider_student_advisor` | MCP | 10 | 1 | 9 | 1.00 | 1.00 |
| `toolbench_weather_pipeline` | ACP | 10 | 5 | 5 | 1.00 | 1.00 |
| `toolbench_weather_pipeline` | MCP | 10 | 1 | 9 | 1.00 | 1.00 |
| `humaneval_fib4` | ACP | 10 | 2 | 8 | 1.00 | 1.00 |
| `humaneval_fib4` | MCP | 10 | 2 | 8 | 1.00 | 1.00 |
| `humaneval_derivative` | ACP | 10 | 1 | 9 | 1.00 | 1.00 |
| `humaneval_derivative` | MCP | 10 | 1 | 9 | 1.00 | 1.00 |
| `humaneval_circular_shift` | ACP | 10 | 3 | 7 | 1.00 | 1.00 |
| `humaneval_circular_shift` | MCP | 10 | 2 | 8 | 1.00 | 1.00 |
| `spider_employee_manager` | ACP | 10 | 3 | 7 | 1.00 | 1.00 |
| `spider_employee_manager` | MCP | 10 | 1 | 9 | 1.00 | 1.00 |
| `spider_department_budget` | ACP | 10 | 3 | 7 | 1.00 | 1.00 |
| `spider_department_budget` | MCP | 10 | 1 | 9 | 1.00 | 1.00 |
| `spider_product_popularity` | ACP | 10 | 4 | 6 | 1.00 | 1.00 |
| `spider_product_popularity` | MCP | 10 | 4 | 6 | 1.00 | 1.00 |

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
| `humaneval_has_close_elements` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 6923 | 8.9 |
| `humaneval_has_close_elements` | MCP | 1.00 | 1.2 | 0.2 | — | 573 | 1.5 |
| `humaneval_sort_third` | ACP | 1.00 | 17.8 | 2.2 | 2.2 | 8243 | 9.6 |
| `humaneval_sort_third` | MCP | 1.00 | 1.1 | 0.1 | — | 626 | 1.9 |
| `spider_concert_hall` | ACP | 1.00 | 17.4 | 2.1 | 2.1 | 6513 | 8.7 |
| `spider_concert_hall` | MCP | 1.00 | 1.0 | 0.0 | — | 399 | 1.0 |
| `spider_student_advisor` | ACP | 1.00 | 16.6 | 1.9 | 1.9 | 5552 | 7.5 |
| `spider_student_advisor` | MCP | 1.00 | 1.0 | 0.0 | — | 341 | 0.8 |
| `toolbench_weather_pipeline` | ACP | 1.00 | 15.8 | 1.7 | 1.7 | 7048 | 9.0 |
| `toolbench_weather_pipeline` | MCP | 1.00 | 1.0 | 0.0 | — | 548 | 1.2 |
| `humaneval_fib4` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 8728 | 9.9 |
| `humaneval_fib4` | MCP | 1.00 | 1.1 | 0.1 | — | 739 | 1.8 |
| `humaneval_derivative` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 6851 | 120.1 |
| `humaneval_derivative` | MCP | 1.00 | 1.0 | 0.0 | — | 488 | 1.0 |
| `humaneval_circular_shift` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 7388 | 9.1 |
| `humaneval_circular_shift` | MCP | 1.00 | 1.1 | 0.1 | — | 743 | 2.2 |
| `spider_employee_manager` | ACP | 1.00 | 17.4 | 2.1 | 2.1 | 6144 | 8.0 |
| `spider_employee_manager` | MCP | 1.00 | 1.0 | 0.0 | — | 403 | 0.9 |
| `spider_department_budget` | ACP | 1.00 | 17.4 | 2.1 | 2.1 | 6130 | 8.1 |
| `spider_department_budget` | MCP | 1.00 | 1.0 | 0.0 | — | 367 | 0.9 |
| `spider_product_popularity` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 6430 | 8.2 |
| `spider_product_popularity` | MCP | 1.00 | 1.1 | 0.1 | — | 445 | 1.1 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `humaneval_has_close_elements` | 6923 | 573 | 0.1× |
| `humaneval_sort_third` | 8243 | 626 | 0.1× |
| `spider_concert_hall` | 6513 | 399 | 0.1× |
| `spider_student_advisor` | 5552 | 341 | 0.1× |
| `toolbench_weather_pipeline` | 7048 | 548 | 0.1× |
| `humaneval_fib4` | 8728 | 739 | 0.1× |
| `humaneval_derivative` | 6851 | 488 | 0.1× |
| `humaneval_circular_shift` | 7388 | 743 | 0.1× |
| `spider_employee_manager` | 6144 | 403 | 0.1× |
| `spider_department_budget` | 6130 | 367 | 0.1× |
| `spider_product_popularity` | 6430 | 445 | 0.1× |
| **Mean** | **6905** | **516** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### humaneval_has_close_elements / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 7508 | 8.4 |
| 2 | PASS | — | 17 | 2 | 6781 | 8.3 |
| 3 | PASS | — | 17 | 2 | 6853 | 8.2 |
| 4 | PASS | — | 17 | 2 | 7431 | 8.9 |
| 5 | PASS | — | 17 | 2 | 6862 | 8.1 |
| 6 | PASS | — | 17 | 2 | 6804 | 8.3 |
| 7 | PASS | ×1 | 17 | 2 | 6627 | 7.6 |
| 8 | PASS | ×1 | 17 | 2 | 6804 | 7.7 |
| 9 | PASS | — | 17 | 2 | 6750 | 7.4 |
| 10 | PASS | ×1 | 17 | 2 | 6814 | 16.2 |

### humaneval_has_close_elements / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 472 | 0.9 |
| 2 | PASS | — | 1 | 0 | 472 | 0.9 |
| 3 | PASS | — | 1 | 0 | 472 | 1.0 |
| 4 | PASS | — | 1 | 0 | 472 | 1.3 |
| 5 | PASS | — | 1 | 0 | 472 | 1.1 |
| 6 | PASS | — | 1 | 0 | 472 | 1.8 |
| 7 | PASS | ×1 | 2 | 1 | 940 | 2.1 |
| 8 | PASS | — | 1 | 0 | 472 | 3.0 |
| 9 | PASS | — | 1 | 0 | 472 | 1.0 |
| 10 | PASS | ×1 | 2 | 1 | 1013 | 2.1 |

### humaneval_sort_third / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 7652 | 9.2 |
| 2 | PASS | — | 17 | 2 | 7636 | 9.2 |
| 3 | PASS | ×1 | 17 | 2 | 7647 | 8.6 |
| 4 | PASS | — | 17 | 2 | 7656 | 8.5 |
| 5 | PASS | ×1 | 21 | 3 | 11582 | 13.6 |
| 6 | PASS | — | 17 | 2 | 7668 | 8.8 |
| 7 | PASS | ×1 | 17 | 2 | 7446 | 10.2 |
| 8 | PASS | — | 17 | 2 | 7657 | 8.7 |
| 9 | PASS | ×1 | 17 | 2 | 7542 | 9.8 |
| 10 | PASS | ×1 | 21 | 3 | 9946 | 9.2 |

### humaneval_sort_third / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 566 | 1.4 |
| 2 | PASS | — | 1 | 0 | 585 | 1.6 |
| 3 | PASS | — | 1 | 0 | 566 | 1.7 |
| 4 | PASS | — | 1 | 0 | 566 | 1.7 |
| 5 | PASS | — | 1 | 0 | 569 | 1.6 |
| 6 | PASS | — | 1 | 0 | 566 | 1.6 |
| 7 | PASS | ×1 | 2 | 1 | 1138 | 2.9 |
| 8 | PASS | — | 1 | 0 | 569 | 1.8 |
| 9 | PASS | — | 1 | 0 | 566 | 1.6 |
| 10 | PASS | — | 1 | 0 | 566 | 3.0 |

### spider_concert_hall / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 8156 | 8.7 |
| 2 | PASS | — | 17 | 2 | 6427 | 9.3 |
| 3 | PASS | — | 17 | 2 | 6301 | 7.5 |
| 4 | PASS | — | 17 | 2 | 6232 | 7.9 |
| 5 | PASS | — | 17 | 2 | 6260 | 9.2 |
| 6 | PASS | — | 17 | 2 | 6442 | 10.2 |
| 7 | PASS | — | 17 | 2 | 6334 | 9.4 |
| 8 | PASS | — | 17 | 2 | 6358 | 8.9 |
| 9 | PASS | — | 17 | 2 | 6195 | 7.7 |
| 10 | PASS | — | 17 | 2 | 6428 | 8.3 |

### spider_concert_hall / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 399 | 1.1 |
| 2 | PASS | — | 1 | 0 | 399 | 1.1 |
| 3 | PASS | — | 1 | 0 | 399 | 0.9 |
| 4 | PASS | — | 1 | 0 | 399 | 1.2 |
| 5 | PASS | — | 1 | 0 | 399 | 1.0 |
| 6 | PASS | — | 1 | 0 | 399 | 1.1 |
| 7 | PASS | — | 1 | 0 | 399 | 0.9 |
| 8 | PASS | — | 1 | 0 | 399 | 0.9 |
| 9 | PASS | — | 1 | 0 | 399 | 0.9 |
| 10 | PASS | — | 1 | 0 | 399 | 1.0 |

### spider_student_advisor / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 5781 | 7.1 |
| 2 | PASS | — | 17 | 2 | 5709 | 7.8 |
| 3 | PASS | — | 17 | 2 | 5701 | 7.4 |
| 4 | PASS | ×1 | 17 | 2 | 5516 | 6.3 |
| 5 | PASS | — | 17 | 2 | 5713 | 6.9 |
| 6 | PASS | — | 17 | 2 | 5766 | 8.7 |
| 7 | PASS | — | 17 | 2 | 5695 | 6.8 |
| 8 | PASS | — | 13 | 1 | 4298 | 7.3 |
| 9 | PASS | — | 17 | 2 | 5761 | 8.6 |
| 10 | PASS | — | 17 | 2 | 5579 | 7.7 |

### spider_student_advisor / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 341 | 0.7 |
| 2 | PASS | — | 1 | 0 | 341 | 0.9 |
| 3 | PASS | — | 1 | 0 | 341 | 0.9 |
| 4 | PASS | ×1 | 1 | 0 | 341 | 0.9 |
| 5 | PASS | — | 1 | 0 | 341 | 0.9 |
| 6 | PASS | — | 1 | 0 | 341 | 0.7 |
| 7 | PASS | — | 1 | 0 | 341 | 0.8 |
| 8 | PASS | — | 1 | 0 | 341 | 0.8 |
| 9 | PASS | — | 1 | 0 | 341 | 0.8 |
| 10 | PASS | — | 1 | 0 | 341 | 0.9 |

### toolbench_weather_pipeline / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 7515 | 9.3 |
| 2 | PASS | ×1 | 17 | 2 | 7609 | 9.0 |
| 3 | PASS | ×1 | 17 | 2 | 7643 | 9.1 |
| 4 | PASS | ×1 | 17 | 2 | 7537 | 9.0 |
| 5 | PASS | — | 13 | 1 | 5858 | 9.2 |
| 6 | PASS | — | 13 | 1 | 5949 | 8.8 |
| 7 | PASS | ×1 | 13 | 1 | 5752 | 8.2 |
| 8 | PASS | — | 17 | 2 | 7546 | 8.5 |
| 9 | PASS | — | 17 | 2 | 7618 | 9.6 |
| 10 | PASS | — | 17 | 2 | 7452 | 9.1 |

### toolbench_weather_pipeline / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 547 | 1.2 |
| 2 | PASS | — | 1 | 0 | 555 | 1.0 |
| 3 | PASS | — | 1 | 0 | 547 | 1.2 |
| 4 | PASS | — | 1 | 0 | 547 | 1.2 |
| 5 | PASS | — | 1 | 0 | 547 | 1.3 |
| 6 | PASS | — | 1 | 0 | 547 | 1.1 |
| 7 | PASS | ×1 | 1 | 0 | 547 | 1.0 |
| 8 | PASS | — | 1 | 0 | 547 | 1.2 |
| 9 | PASS | — | 1 | 0 | 547 | 1.2 |
| 10 | PASS | — | 1 | 0 | 550 | 1.2 |

### humaneval_fib4 / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 8742 | 9.4 |
| 2 | PASS | ×1 | 17 | 2 | 8408 | 10.4 |
| 3 | PASS | — | 17 | 2 | 8733 | 9.3 |
| 4 | PASS | — | 17 | 2 | 8751 | 9.8 |
| 5 | PASS | — | 17 | 2 | 8846 | 11.6 |
| 6 | PASS | — | 17 | 2 | 8785 | 9.8 |
| 7 | PASS | — | 17 | 2 | 8738 | 9.8 |
| 8 | PASS | ×1 | 17 | 2 | 8639 | 9.0 |
| 9 | PASS | — | 17 | 2 | 8817 | 10.1 |
| 10 | PASS | — | 17 | 2 | 8821 | 9.4 |

### humaneval_fib4 / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 651 | 1.7 |
| 2 | PASS | ×1 | 2 | 1 | 1291 | 3.4 |
| 3 | PASS | — | 1 | 0 | 707 | 1.7 |
| 4 | PASS | — | 1 | 0 | 721 | 2.0 |
| 5 | PASS | — | 1 | 0 | 669 | 1.6 |
| 6 | PASS | — | 1 | 0 | 669 | 1.4 |
| 7 | PASS | — | 1 | 0 | 710 | 1.9 |
| 8 | PASS | ×1 | 1 | 0 | 668 | 1.4 |
| 9 | PASS | — | 1 | 0 | 651 | 1.4 |
| 10 | PASS | — | 1 | 0 | 651 | 1.4 |

### humaneval_derivative / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 6739 | 8.9 |
| 2 | PASS | — | 17 | 2 | 6789 | 8.5 |
| 3 | PASS | — | 17 | 2 | 6735 | 11.1 |
| 4 | PASS | ×1 | 17 | 2 | 6770 | 9.4 |
| 5 | PASS | — | 17 | 2 | 6727 | 1119.6 |
| 6 | PASS | — | 17 | 2 | 7262 | 9.1 |
| 7 | PASS | — | 17 | 2 | 6718 | 8.8 |
| 8 | PASS | — | 17 | 2 | 6869 | 8.6 |
| 9 | PASS | — | 17 | 2 | 7222 | 9.1 |
| 10 | PASS | — | 17 | 2 | 6676 | 8.0 |

### humaneval_derivative / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 488 | 0.9 |
| 2 | PASS | — | 1 | 0 | 488 | 1.0 |
| 3 | PASS | — | 1 | 0 | 488 | 1.1 |
| 4 | PASS | ×1 | 1 | 0 | 488 | 0.9 |
| 5 | PASS | — | 1 | 0 | 488 | 0.9 |
| 6 | PASS | — | 1 | 0 | 488 | 1.1 |
| 7 | PASS | — | 1 | 0 | 488 | 1.2 |
| 8 | PASS | — | 1 | 0 | 488 | 0.9 |
| 9 | PASS | — | 1 | 0 | 488 | 1.1 |
| 10 | PASS | — | 1 | 0 | 488 | 1.0 |

### humaneval_circular_shift / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 7320 | 8.9 |
| 2 | PASS | ×1 | 17 | 2 | 7099 | 9.0 |
| 3 | PASS | ×1 | 17 | 2 | 7223 | 10.2 |
| 4 | PASS | ×1 | 17 | 2 | 7552 | 9.5 |
| 5 | PASS | — | 17 | 2 | 7474 | 8.8 |
| 6 | PASS | — | 17 | 2 | 7389 | 9.6 |
| 7 | PASS | — | 17 | 2 | 7450 | 8.6 |
| 8 | PASS | — | 17 | 2 | 7461 | 9.0 |
| 9 | PASS | — | 17 | 2 | 7474 | 9.1 |
| 10 | PASS | — | 17 | 2 | 7436 | 8.7 |

### humaneval_circular_shift / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 536 | 1.2 |
| 2 | PASS | ×1 | 2 | 1 | 1046 | 2.7 |
| 3 | PASS | — | 1 | 0 | 1213 | 4.7 |
| 4 | PASS | ×1 | 1 | 0 | 787 | 2.7 |
| 5 | PASS | — | 1 | 0 | 536 | 1.3 |
| 6 | PASS | — | 1 | 0 | 536 | 1.6 |
| 7 | PASS | — | 1 | 0 | 536 | 1.4 |
| 8 | PASS | — | 1 | 0 | 1157 | 4.2 |
| 9 | PASS | — | 1 | 0 | 550 | 1.5 |
| 10 | PASS | — | 1 | 0 | 536 | 1.3 |

### spider_employee_manager / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 5993 | 7.5 |
| 2 | PASS | ×1 | 21 | 3 | 7759 | 8.7 |
| 3 | PASS | — | 17 | 2 | 5907 | 6.6 |
| 4 | PASS | ×1 | 17 | 2 | 5960 | 7.7 |
| 5 | PASS | — | 17 | 2 | 6037 | 6.6 |
| 6 | PASS | — | 17 | 2 | 5972 | 7.9 |
| 7 | PASS | — | 17 | 2 | 5947 | 7.0 |
| 8 | PASS | — | 17 | 2 | 5902 | 7.0 |
| 9 | PASS | ×1 | 17 | 2 | 5953 | 13.5 |
| 10 | PASS | — | 17 | 2 | 6008 | 7.7 |

### spider_employee_manager / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 405 | 0.7 |
| 2 | PASS | — | 1 | 0 | 403 | 0.9 |
| 3 | PASS | — | 1 | 0 | 403 | 0.9 |
| 4 | PASS | ×1 | 1 | 0 | 403 | 0.9 |
| 5 | PASS | — | 1 | 0 | 403 | 0.8 |
| 6 | PASS | — | 1 | 0 | 403 | 0.9 |
| 7 | PASS | — | 1 | 0 | 403 | 1.0 |
| 8 | PASS | — | 1 | 0 | 403 | 0.8 |
| 9 | PASS | — | 1 | 0 | 403 | 1.0 |
| 10 | PASS | — | 1 | 0 | 403 | 1.1 |

### spider_department_budget / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 5983 | 8.8 |
| 2 | PASS | — | 17 | 2 | 5900 | 7.9 |
| 3 | PASS | — | 17 | 2 | 6011 | 8.9 |
| 4 | PASS | ×1 | 17 | 2 | 5940 | 7.7 |
| 5 | PASS | — | 17 | 2 | 5989 | 8.0 |
| 6 | PASS | — | 17 | 2 | 5879 | 7.2 |
| 7 | PASS | ×1 | 21 | 3 | 7765 | 8.0 |
| 8 | PASS | — | 17 | 2 | 6013 | 7.7 |
| 9 | PASS | — | 17 | 2 | 5924 | 9.1 |
| 10 | PASS | — | 17 | 2 | 5899 | 8.0 |

### spider_department_budget / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 367 | 0.8 |
| 2 | PASS | — | 1 | 0 | 367 | 0.9 |
| 3 | PASS | — | 1 | 0 | 367 | 1.0 |
| 4 | PASS | — | 1 | 0 | 367 | 0.9 |
| 5 | PASS | — | 1 | 0 | 367 | 0.8 |
| 6 | PASS | — | 1 | 0 | 367 | 1.0 |
| 7 | PASS | ×1 | 1 | 0 | 367 | 1.0 |
| 8 | PASS | — | 1 | 0 | 367 | 0.8 |
| 9 | PASS | — | 1 | 0 | 367 | 0.8 |
| 10 | PASS | — | 1 | 0 | 367 | 0.9 |

### spider_product_popularity / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 6526 | 8.3 |
| 2 | PASS | ×1 | 17 | 2 | 6473 | 8.4 |
| 3 | PASS | ×1 | 17 | 2 | 6413 | 8.5 |
| 4 | PASS | — | 17 | 2 | 6530 | 7.6 |
| 5 | PASS | — | 17 | 2 | 6473 | 8.5 |
| 6 | PASS | — | 17 | 2 | 6200 | 8.0 |
| 7 | PASS | — | 17 | 2 | 6302 | 8.5 |
| 8 | PASS | ×1 | 17 | 2 | 6452 | 8.4 |
| 9 | PASS | — | 17 | 2 | 6592 | 9.0 |
| 10 | PASS | ×1 | 17 | 2 | 6337 | 7.5 |

### spider_product_popularity / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 391 | 0.8 |
| 2 | PASS | ×1 | 1 | 0 | 391 | 1.4 |
| 3 | PASS | ×1 | 1 | 0 | 391 | 0.8 |
| 4 | PASS | — | 1 | 0 | 391 | 0.9 |
| 5 | PASS | — | 1 | 0 | 391 | 1.0 |
| 6 | PASS | — | 1 | 0 | 391 | 0.8 |
| 7 | PASS | — | 1 | 0 | 391 | 0.8 |
| 8 | PASS | ×1 | 1 | 0 | 391 | 0.8 |
| 9 | PASS | — | 1 | 0 | 391 | 0.8 |
| 10 | PASS | ×1 | 2 | 1 | 932 | 2.9 |

