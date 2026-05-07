# Benchmark Run: 2026-04-12_012126_v2-ps-eps0.2

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-12_012126_v2-ps-eps0.2` |
| Date / Time | 2026-04-12 01:21:26 |
| Label | v2-ps-eps0.2 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 10 |
| Noise rate (ε) | 0.2 |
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
| `spider_product_popularity` | 0.90 | 1.00 | -0.10 | **MCP** |
| **Mean** | **0.99** | **0.99** | **+0.00** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 10 | 6 | 4 | 1.00 | 1.00 |
| `humaneval_has_close_elements` | MCP | 10 | 1 | 9 | 1.00 | 1.00 |
| `humaneval_sort_third` | ACP | 10 | 6 | 4 | 1.00 | 1.00 |
| `humaneval_sort_third` | MCP | 10 | 2 | 8 | 1.00 | 1.00 |
| `spider_concert_hall` | ACP | 10 | 5 | 5 | 1.00 | 1.00 |
| `spider_concert_hall` | MCP | 10 | 3 | 7 | 1.00 | 1.00 |
| `spider_student_advisor` | ACP | 10 | 6 | 4 | 1.00 | 1.00 |
| `spider_student_advisor` | MCP | 10 | 4 | 6 | 1.00 | 1.00 |
| `toolbench_weather_pipeline` | ACP | 10 | 8 | 2 | 1.00 | 1.00 |
| `toolbench_weather_pipeline` | MCP | 10 | 5 | 5 | 1.00 | 1.00 |
| `humaneval_fib4` | ACP | 10 | 6 | 4 | 1.00 | 1.00 |
| `humaneval_fib4` | MCP | 10 | 4 | 6 | 1.00 | 1.00 |
| `humaneval_derivative` | ACP | 10 | 7 | 3 | 1.00 | 1.00 |
| `humaneval_derivative` | MCP | 10 | 3 | 7 | 1.00 | 1.00 |
| `humaneval_circular_shift` | ACP | 10 | 5 | 5 | 1.00 | 1.00 |
| `humaneval_circular_shift` | MCP | 10 | 1 | 9 | 1.00 | 1.00 |
| `spider_employee_manager` | ACP | 10 | 4 | 6 | 1.00 | 1.00 |
| `spider_employee_manager` | MCP | 10 | 1 | 9 | 1.00 | 1.00 |
| `spider_department_budget` | ACP | 10 | 5 | 5 | 1.00 | 1.00 |
| `spider_department_budget` | MCP | 10 | 2 | 8 | 1.00 | 1.00 |
| `spider_product_popularity` | ACP | 10 | 7 | 3 | 1.00 | 0.67 |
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
| `spider_product_popularity` | ACP | 9 | 0 | 0 | 1 | 1.00 | 1.00 | 0.00 |
| `spider_product_popularity` | MCP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 1.00 | 18.2 | 2.3 | 2.3 | 7790 | 9.4 |
| `humaneval_has_close_elements` | MCP | 1.00 | 1.0 | 0.0 | — | 472 | 1.1 |
| `humaneval_sort_third` | ACP | 1.00 | 17.8 | 2.2 | 2.2 | 8314 | 9.5 |
| `humaneval_sort_third` | MCP | 1.00 | 1.1 | 0.1 | — | 636 | 1.7 |
| `spider_concert_hall` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 6254 | 8.2 |
| `spider_concert_hall` | MCP | 1.00 | 1.1 | 0.1 | — | 443 | 1.3 |
| `spider_student_advisor` | ACP | 1.00 | 18.2 | 2.3 | 2.3 | 6276 | 8.0 |
| `spider_student_advisor` | MCP | 1.00 | 1.2 | 0.2 | — | 411 | 1.0 |
| `toolbench_weather_pipeline` | ACP | 1.00 | 16.2 | 1.8 | 1.8 | 7254 | 9.8 |
| `toolbench_weather_pipeline` | MCP | 0.90 | 1.2 | 0.2 | — | 659 | 1.4 |
| `humaneval_fib4` | ACP | 1.00 | 17.8 | 2.2 | 2.2 | 9397 | 10.6 |
| `humaneval_fib4` | MCP | 1.00 | 1.0 | 0.0 | — | 678 | 1.6 |
| `humaneval_derivative` | ACP | 1.00 | 17.8 | 2.2 | 2.2 | 7339 | 9.5 |
| `humaneval_derivative` | MCP | 1.00 | 1.2 | 0.2 | — | 586 | 1.4 |
| `humaneval_circular_shift` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 7448 | 9.3 |
| `humaneval_circular_shift` | MCP | 1.00 | 1.1 | 0.1 | — | 948 | 3.1 |
| `spider_employee_manager` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 5949 | 7.6 |
| `spider_employee_manager` | MCP | 1.00 | 1.1 | 0.1 | — | 441 | 0.9 |
| `spider_department_budget` | ACP | 1.00 | 17.8 | 2.2 | 2.2 | 6357 | 8.3 |
| `spider_department_budget` | MCP | 1.00 | 1.1 | 0.1 | — | 403 | 1.0 |
| `spider_product_popularity` | ACP | 0.90 | 17.8 | 2.3 | 2.3 | 6902 | 9.5 |
| `spider_product_popularity` | MCP | 1.00 | 1.2 | 0.2 | — | 481 | 1.3 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `humaneval_has_close_elements` | 7790 | 472 | 0.1× |
| `humaneval_sort_third` | 8314 | 636 | 0.1× |
| `spider_concert_hall` | 6254 | 443 | 0.1× |
| `spider_student_advisor` | 6276 | 411 | 0.1× |
| `toolbench_weather_pipeline` | 7254 | 659 | 0.1× |
| `humaneval_fib4` | 9397 | 678 | 0.1× |
| `humaneval_derivative` | 7339 | 586 | 0.1× |
| `humaneval_circular_shift` | 7448 | 948 | 0.1× |
| `spider_employee_manager` | 5949 | 441 | 0.1× |
| `spider_department_budget` | 6357 | 403 | 0.1× |
| `spider_product_popularity` | 6902 | 481 | 0.1× |
| **Mean** | **7207** | **560** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### humaneval_has_close_elements / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 7373 | 8.8 |
| 2 | PASS | — | 17 | 2 | 6794 | 8.1 |
| 3 | PASS | ×1 | 21 | 3 | 10442 | 15.9 |
| 4 | PASS | — | 17 | 2 | 6841 | 8.1 |
| 5 | PASS | ×1 | 17 | 2 | 6794 | 7.6 |
| 6 | PASS | ×1 | 17 | 2 | 6775 | 8.0 |
| 7 | PASS | — | 17 | 2 | 6759 | 7.4 |
| 8 | PASS | ×1 | 21 | 3 | 9019 | 9.5 |
| 9 | PASS | ×1 | 21 | 3 | 10289 | 11.5 |
| 10 | PASS | — | 17 | 2 | 6812 | 8.7 |

### humaneval_has_close_elements / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 472 | 1.1 |
| 2 | PASS | — | 1 | 0 | 472 | 1.0 |
| 3 | PASS | — | 1 | 0 | 472 | 1.2 |
| 4 | PASS | — | 1 | 0 | 472 | 1.0 |
| 5 | PASS | — | 1 | 0 | 472 | 1.0 |
| 6 | PASS | — | 1 | 0 | 472 | 1.0 |
| 7 | PASS | — | 1 | 0 | 472 | 2.0 |
| 8 | PASS | — | 1 | 0 | 472 | 1.0 |
| 9 | PASS | — | 1 | 0 | 472 | 0.9 |
| 10 | PASS | — | 1 | 0 | 472 | 1.0 |

### humaneval_sort_third / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 7818 | 9.8 |
| 2 | PASS | ×1 | 17 | 2 | 7536 | 8.5 |
| 3 | PASS | ×1 | 17 | 2 | 7989 | 8.8 |
| 4 | PASS | — | 17 | 2 | 7875 | 9.0 |
| 5 | PASS | — | 17 | 2 | 7621 | 8.9 |
| 6 | PASS | — | 17 | 2 | 7477 | 8.6 |
| 7 | PASS | ×1 | 17 | 2 | 7461 | 8.9 |
| 8 | PASS | ×1 | 21 | 3 | 11866 | 13.5 |
| 9 | PASS | — | 17 | 2 | 7402 | 9.2 |
| 10 | PASS | ×1 | 21 | 3 | 10092 | 10.2 |

### humaneval_sort_third / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 576 | 1.7 |
| 2 | PASS | — | 1 | 0 | 577 | 1.7 |
| 3 | PASS | ×1 | 1 | 0 | 566 | 1.6 |
| 4 | PASS | — | 1 | 0 | 566 | 1.6 |
| 5 | PASS | — | 1 | 0 | 567 | 1.4 |
| 6 | PASS | — | 1 | 0 | 569 | 1.5 |
| 7 | PASS | ×1 | 2 | 1 | 1243 | 3.0 |
| 8 | PASS | — | 1 | 0 | 567 | 1.6 |
| 9 | PASS | — | 1 | 0 | 567 | 1.5 |
| 10 | PASS | — | 1 | 0 | 566 | 1.5 |

### spider_concert_hall / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 6219 | 8.3 |
| 2 | PASS | ×1 | 17 | 2 | 6296 | 7.6 |
| 3 | PASS | ×1 | 17 | 2 | 6224 | 7.8 |
| 4 | PASS | — | 17 | 2 | 6247 | 8.9 |
| 5 | PASS | ×1 | 17 | 2 | 6333 | 8.2 |
| 6 | PASS | — | 17 | 2 | 6311 | 8.7 |
| 7 | PASS | ×1 | 17 | 2 | 6269 | 8.7 |
| 8 | PASS | — | 17 | 2 | 6190 | 8.1 |
| 9 | PASS | — | 17 | 2 | 6154 | 7.5 |
| 10 | PASS | — | 17 | 2 | 6299 | 8.7 |

### spider_concert_hall / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 399 | 1.3 |
| 2 | PASS | — | 1 | 0 | 399 | 1.0 |
| 3 | PASS | ×1 | 2 | 1 | 842 | 2.1 |
| 4 | PASS | — | 1 | 0 | 399 | 1.0 |
| 5 | PASS | — | 1 | 0 | 399 | 1.2 |
| 6 | PASS | — | 1 | 0 | 399 | 1.2 |
| 7 | PASS | ×1 | 1 | 0 | 399 | 2.0 |
| 8 | PASS | — | 1 | 0 | 399 | 1.0 |
| 9 | PASS | — | 1 | 0 | 399 | 0.9 |
| 10 | PASS | — | 1 | 0 | 399 | 1.1 |

### spider_student_advisor / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 5522 | 7.0 |
| 2 | PASS | — | 17 | 2 | 5694 | 8.6 |
| 3 | PASS | ×1 | 21 | 3 | 8482 | 10.0 |
| 4 | PASS | ×1 | 17 | 2 | 5698 | 7.7 |
| 5 | PASS | ×1 | 21 | 3 | 7278 | 8.0 |
| 6 | PASS | — | 17 | 2 | 5758 | 7.9 |
| 7 | PASS | — | 17 | 2 | 5709 | 6.7 |
| 8 | PASS | — | 17 | 2 | 5743 | 9.3 |
| 9 | PASS | ×1 | 17 | 2 | 5559 | 7.3 |
| 10 | PASS | ×1 | 21 | 3 | 7321 | 7.8 |

### spider_student_advisor / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 341 | 0.9 |
| 2 | PASS | — | 1 | 0 | 341 | 0.7 |
| 3 | PASS | — | 1 | 0 | 341 | 1.4 |
| 4 | PASS | ×1 | 1 | 0 | 341 | 0.8 |
| 5 | PASS | — | 1 | 0 | 341 | 0.7 |
| 6 | PASS | — | 1 | 0 | 341 | 0.8 |
| 7 | PASS | — | 1 | 0 | 341 | 0.8 |
| 8 | PASS | — | 1 | 0 | 341 | 0.9 |
| 9 | PASS | ×1 | 2 | 1 | 672 | 1.8 |
| 10 | PASS | ×1 | 2 | 1 | 708 | 1.5 |

### toolbench_weather_pipeline / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 13 | 1 | 5903 | 8.3 |
| 2 | PASS | ×1 | 17 | 2 | 7617 | 9.0 |
| 3 | PASS | ×1 | 17 | 2 | 7684 | 10.4 |
| 4 | PASS | ×1 | 17 | 2 | 7643 | 8.9 |
| 5 | PASS | ×1 | 17 | 2 | 7474 | 8.8 |
| 6 | PASS | — | 13 | 1 | 5706 | 8.5 |
| 7 | PASS | ×1 | 21 | 3 | 9830 | 10.3 |
| 8 | PASS | ×1 | 17 | 2 | 7518 | 9.3 |
| 9 | PASS | ×1 | 17 | 2 | 7451 | 9.1 |
| 10 | PASS | — | 13 | 1 | 5716 | 15.5 |

### toolbench_weather_pipeline / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 545 | 1.5 |
| 2 | PASS | ×1 | 2 | 1 | 1135 | 2.1 |
| 3 | PASS | ×1 | 1 | 0 | 547 | 1.3 |
| 4 | PASS | — | 1 | 0 | 547 | 1.1 |
| 5 | PASS | ×1 | 1 | 0 | 547 | 1.2 |
| 6 | PASS | — | 1 | 0 | 547 | 1.2 |
| 7 | PASS | — | 1 | 0 | 547 | 1.1 |
| 8 | PASS | — | 1 | 0 | 547 | 1.0 |
| 9 | PASS | ×1 | 2 | 1 | 1083 | 2.0 |
| 10 | PASS | — | 1 | 0 | 547 | 1.1 |

### humaneval_fib4 / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 8786 | 9.5 |
| 2 | PASS | — | 17 | 2 | 8668 | 9.3 |
| 3 | PASS | — | 17 | 2 | 8867 | 11.2 |
| 4 | PASS | — | 17 | 2 | 8820 | 9.7 |
| 5 | PASS | ×1 | 17 | 2 | 8765 | 9.9 |
| 6 | PASS | ×1 | 17 | 2 | 8855 | 10.4 |
| 7 | PASS | — | 17 | 2 | 8756 | 11.0 |
| 8 | PASS | ×1 | 21 | 3 | 11940 | 11.3 |
| 9 | PASS | ×1 | 21 | 3 | 11653 | 13.8 |
| 10 | PASS | ×1 | 17 | 2 | 8857 | 10.0 |

### humaneval_fib4 / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 669 | 1.5 |
| 2 | PASS | — | 1 | 0 | 707 | 1.7 |
| 3 | PASS | — | 1 | 0 | 703 | 1.8 |
| 4 | PASS | — | 1 | 0 | 651 | 1.3 |
| 5 | PASS | ×1 | 1 | 0 | 668 | 1.4 |
| 6 | PASS | ×1 | 1 | 0 | 669 | 2.0 |
| 7 | PASS | — | 1 | 0 | 707 | 1.9 |
| 8 | PASS | ×1 | 1 | 0 | 651 | 1.3 |
| 9 | PASS | — | 1 | 0 | 703 | 1.8 |
| 10 | PASS | — | 1 | 0 | 651 | 1.6 |

### humaneval_derivative / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 6824 | 8.3 |
| 2 | PASS | ×1 | 17 | 2 | 6762 | 8.8 |
| 3 | PASS | ×1 | 21 | 3 | 9476 | 11.5 |
| 4 | PASS | — | 17 | 2 | 6883 | 9.6 |
| 5 | PASS | — | 17 | 2 | 7225 | 9.6 |
| 6 | PASS | ×1 | 17 | 2 | 6720 | 9.9 |
| 7 | PASS | ×1 | 21 | 3 | 8747 | 11.8 |
| 8 | PASS | ×1 | 17 | 2 | 6614 | 8.6 |
| 9 | PASS | ×1 | 17 | 2 | 6821 | 8.1 |
| 10 | PASS | ×1 | 17 | 2 | 7318 | 9.2 |

### humaneval_derivative / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 488 | 0.9 |
| 2 | PASS | ×1 | 1 | 0 | 488 | 1.1 |
| 3 | PASS | ×1 | 2 | 1 | 979 | 3.2 |
| 4 | PASS | — | 1 | 0 | 488 | 1.4 |
| 5 | PASS | — | 1 | 0 | 488 | 1.1 |
| 6 | PASS | — | 1 | 0 | 488 | 0.9 |
| 7 | PASS | ×1 | 2 | 1 | 979 | 2.1 |
| 8 | PASS | — | 1 | 0 | 488 | 1.3 |
| 9 | PASS | — | 1 | 0 | 488 | 1.0 |
| 10 | PASS | — | 1 | 0 | 488 | 1.1 |

### humaneval_circular_shift / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 7316 | 9.3 |
| 2 | PASS | — | 17 | 2 | 7468 | 10.9 |
| 3 | PASS | — | 17 | 2 | 7558 | 9.5 |
| 4 | PASS | — | 17 | 2 | 7444 | 9.9 |
| 5 | PASS | ×1 | 17 | 2 | 7432 | 8.9 |
| 6 | PASS | — | 17 | 2 | 7382 | 8.3 |
| 7 | PASS | ×1 | 17 | 2 | 7372 | 8.8 |
| 8 | PASS | ×1 | 17 | 2 | 7501 | 8.7 |
| 9 | PASS | — | 17 | 2 | 7542 | 8.8 |
| 10 | PASS | ×1 | 17 | 2 | 7460 | 9.5 |

### humaneval_circular_shift / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 2 | 1 | 1816 | 5.9 |
| 2 | PASS | — | 1 | 0 | 1240 | 4.5 |
| 3 | PASS | — | 1 | 0 | 536 | 1.2 |
| 4 | PASS | — | 1 | 0 | 536 | 1.2 |
| 5 | PASS | — | 1 | 0 | 1216 | 4.4 |
| 6 | PASS | — | 1 | 0 | 746 | 2.0 |
| 7 | PASS | — | 1 | 0 | 1150 | 4.2 |
| 8 | PASS | — | 1 | 0 | 541 | 1.4 |
| 9 | PASS | — | 1 | 0 | 536 | 1.6 |
| 10 | PASS | — | 1 | 0 | 1161 | 4.2 |

### spider_employee_manager / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 5888 | 7.7 |
| 2 | PASS | — | 17 | 2 | 6038 | 8.2 |
| 3 | PASS | ×1 | 17 | 2 | 5873 | 8.9 |
| 4 | PASS | — | 17 | 2 | 5937 | 7.6 |
| 5 | PASS | — | 17 | 2 | 5938 | 7.0 |
| 6 | PASS | — | 17 | 2 | 5904 | 8.0 |
| 7 | PASS | — | 17 | 2 | 5971 | 6.7 |
| 8 | PASS | ×1 | 17 | 2 | 5975 | 7.0 |
| 9 | PASS | ×1 | 17 | 2 | 5982 | 7.5 |
| 10 | PASS | — | 17 | 2 | 5983 | 7.3 |

### spider_employee_manager / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 2 | 1 | 783 | 1.6 |
| 2 | PASS | — | 1 | 0 | 403 | 0.7 |
| 3 | PASS | — | 1 | 0 | 403 | 0.8 |
| 4 | PASS | — | 1 | 0 | 405 | 0.8 |
| 5 | PASS | — | 1 | 0 | 403 | 0.7 |
| 6 | PASS | — | 1 | 0 | 405 | 1.0 |
| 7 | PASS | — | 1 | 0 | 403 | 1.6 |
| 8 | PASS | — | 1 | 0 | 403 | 0.7 |
| 9 | PASS | — | 1 | 0 | 403 | 0.8 |
| 10 | PASS | — | 1 | 0 | 403 | 0.8 |

### spider_department_budget / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 7678 | 8.1 |
| 2 | PASS | — | 17 | 2 | 5970 | 7.6 |
| 3 | PASS | — | 17 | 2 | 6010 | 7.6 |
| 4 | PASS | ×1 | 17 | 2 | 5863 | 9.7 |
| 5 | PASS | — | 17 | 2 | 5882 | 8.4 |
| 6 | PASS | ×1 | 17 | 2 | 5754 | 7.3 |
| 7 | PASS | — | 17 | 2 | 5891 | 7.3 |
| 8 | PASS | ×1 | 17 | 2 | 5866 | 7.6 |
| 9 | PASS | — | 17 | 2 | 5950 | 8.4 |
| 10 | PASS | ×1 | 21 | 3 | 8709 | 10.5 |

### spider_department_budget / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 367 | 0.9 |
| 2 | PASS | — | 1 | 0 | 367 | 0.9 |
| 3 | PASS | — | 1 | 0 | 367 | 1.1 |
| 4 | PASS | ×1 | 2 | 1 | 727 | 1.6 |
| 5 | PASS | — | 1 | 0 | 367 | 0.9 |
| 6 | PASS | — | 1 | 0 | 367 | 0.8 |
| 7 | PASS | — | 1 | 0 | 367 | 0.8 |
| 8 | PASS | — | 1 | 0 | 367 | 0.8 |
| 9 | PASS | — | 1 | 0 | 367 | 0.8 |
| 10 | PASS | — | 1 | 0 | 367 | 1.6 |

### spider_product_popularity / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 6249 | 9.9 |
| 2 | PASS | — | 17 | 2 | 6239 | 12.5 |
| 3 | PASS | ×1 | 21 | 3 | 9859 | 11.5 |
| 4 | PASS | ×1 | 17 | 2 | 6266 | 8.9 |
| 5 | PASS | ×1 | 17 | 2 | 6374 | 7.8 |
| 6 | PASS | ×1 | 17 | 2 | 6198 | 8.5 |
| 7 | PASS | ×1 | 17 | 2 | 6503 | 9.2 |
| 8 | FAIL | — | 21 | 4 | 8349 | 8.9 |
| 9 | PASS | ×1 | 17 | 2 | 6630 | 8.3 |
| 10 | PASS | ×1 | 17 | 2 | 6354 | 9.2 |

### spider_product_popularity / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 391 | 1.1 |
| 2 | PASS | — | 1 | 0 | 391 | 0.8 |
| 3 | PASS | — | 1 | 0 | 391 | 0.9 |
| 4 | PASS | ×1 | 2 | 1 | 763 | 1.8 |
| 5 | PASS | — | 1 | 0 | 391 | 1.1 |
| 6 | PASS | — | 1 | 0 | 391 | 0.9 |
| 7 | PASS | ×1 | 1 | 0 | 391 | 0.8 |
| 8 | PASS | — | 1 | 0 | 391 | 0.9 |
| 9 | PASS | ×1 | 2 | 1 | 922 | 3.9 |
| 10 | PASS | ×1 | 1 | 0 | 391 | 0.9 |

## Failures

**toolbench_weather_pipeline / MCP**
- trial 3: ORACLE_FAIL [noise×1]

**spider_product_popularity / ACP**
- trial 8: ABORTED [no noise]

