# Benchmark Run: 2026-04-21_021132_v5-sem-eps0.2

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-21_021132_v5-sem-eps0.2` |
| Date / Time | 2026-04-21 02:11:32 |
| Label | v5-sem-eps0.2 |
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
| `humaneval_has_close_elements` | 1.00 | 0.80 | +0.20 | **ACP** |
| `humaneval_sort_third` | 1.00 | 0.90 | +0.10 | **ACP** |
| `spider_concert_hall` | 1.00 | 1.00 | +0.00 | Tied |
| `spider_student_advisor` | 1.00 | 0.60 | +0.40 | **ACP** |
| `toolbench_weather_pipeline` | 1.00 | 0.60 | +0.40 | **ACP** |
| `humaneval_fib4` | 1.00 | 0.90 | +0.10 | **ACP** |
| `humaneval_derivative` | 1.00 | 0.80 | +0.20 | **ACP** |
| `humaneval_circular_shift` | 1.00 | 0.90 | +0.10 | **ACP** |
| `spider_employee_manager` | 1.00 | 1.00 | +0.00 | Tied |
| `spider_department_budget` | 1.00 | 0.50 | +0.50 | **ACP** |
| `spider_product_popularity` | 0.90 | 0.90 | +0.00 | Tied |
| **Mean** | **0.99** | **0.81** | **+0.18** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 10 | 4 | 6 | 1.00 | 1.00 |
| `humaneval_has_close_elements` | MCP | 10 | 2 | 8 | 1.00 | 1.00 |
| `humaneval_sort_third` | ACP | 10 | 3 | 7 | 1.00 | 1.00 |
| `humaneval_sort_third` | MCP | 10 | 1 | 9 | 1.00 | 1.00 |
| `spider_concert_hall` | ACP | 10 | 3 | 7 | 1.00 | 1.00 |
| `spider_concert_hall` | MCP | 10 | 0 | 10 | — | 1.00 |
| `spider_student_advisor` | ACP | 10 | 7 | 3 | 1.00 | 1.00 |
| `spider_student_advisor` | MCP | 10 | 4 | 6 | 1.00 | 1.00 |
| `toolbench_weather_pipeline` | ACP | 10 | 5 | 5 | 1.00 | 1.00 |
| `toolbench_weather_pipeline` | MCP | 10 | 4 | 6 | 1.00 | 1.00 |
| `humaneval_fib4` | ACP | 10 | 4 | 6 | 1.00 | 1.00 |
| `humaneval_fib4` | MCP | 10 | 1 | 9 | 1.00 | 1.00 |
| `humaneval_derivative` | ACP | 10 | 4 | 6 | 1.00 | 1.00 |
| `humaneval_derivative` | MCP | 10 | 2 | 8 | 1.00 | 1.00 |
| `humaneval_circular_shift` | ACP | 10 | 5 | 5 | 1.00 | 1.00 |
| `humaneval_circular_shift` | MCP | 10 | 1 | 9 | 1.00 | 1.00 |
| `spider_employee_manager` | ACP | 10 | 6 | 4 | 1.00 | 1.00 |
| `spider_employee_manager` | MCP | 10 | 0 | 10 | — | 1.00 |
| `spider_department_budget` | ACP | 10 | 8 | 2 | 1.00 | 1.00 |
| `spider_department_budget` | MCP | 10 | 5 | 5 | 1.00 | 1.00 |
| `spider_product_popularity` | ACP | 10 | 5 | 5 | 1.00 | 0.80 |
| `spider_product_popularity` | MCP | 10 | 1 | 9 | 1.00 | 1.00 |

## Confusion Matrix

**TP** = committed + oracle passed  **FP** = committed + oracle failed (wrong answer committed — critical MCP risk)  **FN** = aborted + oracle would pass last output (Strictness Tax)  **TN** = aborted + oracle also fails (correct abort)

| Scenario | Protocol | TP | FP | FN | TN | Precision | Recall | FP Rate |
|---|---|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_has_close_elements` | MCP | 8 | 2 | 0 | 0 | 0.80 | 1.00 | 0.20 |
| `humaneval_sort_third` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_sort_third` | MCP | 9 | 1 | 0 | 0 | 0.90 | 1.00 | 0.10 |
| `spider_concert_hall` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_concert_hall` | MCP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_student_advisor` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_student_advisor` | MCP | 6 | 4 | 0 | 0 | 0.60 | 1.00 | 0.40 |
| `toolbench_weather_pipeline` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `toolbench_weather_pipeline` | MCP | 6 | 4 | 0 | 0 | 0.60 | 1.00 | 0.40 |
| `humaneval_fib4` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_fib4` | MCP | 9 | 1 | 0 | 0 | 0.90 | 1.00 | 0.10 |
| `humaneval_derivative` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_derivative` | MCP | 8 | 2 | 0 | 0 | 0.80 | 1.00 | 0.20 |
| `humaneval_circular_shift` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_circular_shift` | MCP | 9 | 1 | 0 | 0 | 0.90 | 1.00 | 0.10 |
| `spider_employee_manager` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_employee_manager` | MCP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_department_budget` | ACP | 10 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_department_budget` | MCP | 5 | 5 | 0 | 0 | 0.50 | 1.00 | 0.50 |
| `spider_product_popularity` | ACP | 9 | 0 | 0 | 1 | 1.00 | 1.00 | 0.00 |
| `spider_product_popularity` | MCP | 9 | 1 | 0 | 0 | 0.90 | 1.00 | 0.10 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 1.00 | 18.2 | 2.3 | 2.3 | 7626 | 9.1 |
| `humaneval_has_close_elements` | MCP | 0.80 | 1.0 | 0.0 | — | 472 | 1.6 |
| `humaneval_sort_third` | ACP | 1.00 | 18.2 | 2.3 | 2.3 | 8450 | 10.5 |
| `humaneval_sort_third` | MCP | 0.90 | 1.0 | 0.0 | — | 567 | 1.9 |
| `spider_concert_hall` | ACP | 1.00 | 17.8 | 2.2 | 2.2 | 6626 | 9.2 |
| `spider_concert_hall` | MCP | 1.00 | 1.0 | 0.0 | — | 399 | 1.1 |
| `spider_student_advisor` | ACP | 1.00 | 17.8 | 2.2 | 2.2 | 5966 | 9.5 |
| `spider_student_advisor` | MCP | 0.60 | 1.0 | 0.0 | — | 341 | 0.8 |
| `toolbench_weather_pipeline` | ACP | 1.00 | 16.2 | 1.8 | 1.8 | 7223 | 11.9 |
| `toolbench_weather_pipeline` | MCP | 0.60 | 1.0 | 0.0 | — | 547 | 1.1 |
| `humaneval_fib4` | ACP | 1.00 | 18.2 | 2.3 | 2.3 | 9670 | 11.7 |
| `humaneval_fib4` | MCP | 0.90 | 1.0 | 0.0 | — | 681 | 1.6 |
| `humaneval_derivative` | ACP | 1.00 | 18.2 | 2.3 | 2.3 | 7499 | 10.1 |
| `humaneval_derivative` | MCP | 0.80 | 1.0 | 0.0 | — | 511 | 1.6 |
| `humaneval_circular_shift` | ACP | 1.00 | 19.0 | 2.5 | 2.5 | 8643 | 11.2 |
| `humaneval_circular_shift` | MCP | 0.90 | 1.0 | 0.0 | — | 829 | 2.6 |
| `spider_employee_manager` | ACP | 1.00 | 19.0 | 2.5 | 2.5 | 6823 | 8.2 |
| `spider_employee_manager` | MCP | 1.00 | 1.0 | 0.0 | — | 404 | 1.0 |
| `spider_department_budget` | ACP | 1.00 | 20.2 | 2.8 | 2.8 | 7360 | 9.6 |
| `spider_department_budget` | MCP | 0.50 | 1.0 | 0.0 | — | 367 | 1.0 |
| `spider_product_popularity` | ACP | 0.90 | 18.2 | 2.4 | 2.4 | 6928 | 9.8 |
| `spider_product_popularity` | MCP | 0.90 | 1.0 | 0.0 | — | 391 | 1.0 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `humaneval_has_close_elements` | 7626 | 472 | 0.1× |
| `humaneval_sort_third` | 8450 | 567 | 0.1× |
| `spider_concert_hall` | 6626 | 399 | 0.1× |
| `spider_student_advisor` | 5966 | 341 | 0.1× |
| `toolbench_weather_pipeline` | 7223 | 547 | 0.1× |
| `humaneval_fib4` | 9670 | 681 | 0.1× |
| `humaneval_derivative` | 7499 | 511 | 0.1× |
| `humaneval_circular_shift` | 8643 | 829 | 0.1× |
| `spider_employee_manager` | 6823 | 404 | 0.1× |
| `spider_department_budget` | 7360 | 367 | 0.0× |
| `spider_product_popularity` | 6928 | 391 | 0.1× |
| **Mean** | **7529** | **501** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### humaneval_has_close_elements / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 7478 | 8.8 |
| 2 | PASS | — | 17 | 2 | 6821 | 8.8 |
| 3 | PASS | ×1 | 21 | 3 | 8758 | 8.5 |
| 4 | PASS | ×1 | 21 | 3 | 8789 | 9.8 |
| 5 | PASS | — | 17 | 2 | 7512 | 9.4 |
| 6 | PASS | ×1 | 21 | 3 | 8899 | 10.3 |
| 7 | PASS | ×1 | 17 | 2 | 6691 | 8.4 |
| 8 | PASS | — | 17 | 2 | 7401 | 10.3 |
| 9 | PASS | — | 17 | 2 | 6742 | 8.6 |
| 10 | PASS | — | 17 | 2 | 7171 | 7.6 |

### humaneval_has_close_elements / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 472 | 1.1 |
| 2 | PASS | — | 1 | 0 | 472 | 1.1 |
| 3 | PASS | ×1 | 1 | 0 | 472 | 1.3 |
| 4 | PASS | ×1 | 1 | 0 | 472 | 1.2 |
| 5 | PASS | — | 1 | 0 | 472 | 1.5 |
| 6 | PASS | — | 1 | 0 | 472 | 0.9 |
| 7 | PASS | — | 1 | 0 | 472 | 1.8 |
| 8 | PASS | — | 1 | 0 | 472 | 4.8 |
| 9 | PASS | — | 1 | 0 | 472 | 1.1 |
| 10 | PASS | — | 1 | 0 | 472 | 1.1 |

### humaneval_sort_third / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 7796 | 8.9 |
| 2 | PASS | — | 17 | 2 | 7841 | 10.0 |
| 3 | PASS | — | 17 | 2 | 7895 | 9.6 |
| 4 | PASS | — | 17 | 2 | 7456 | 9.4 |
| 5 | PASS | ×1 | 21 | 3 | 10245 | 15.8 |
| 6 | PASS | — | 17 | 2 | 7678 | 9.3 |
| 7 | PASS | ×1 | 21 | 3 | 10098 | 11.0 |
| 8 | PASS | — | 17 | 2 | 7574 | 10.2 |
| 9 | PASS | ×1 | 21 | 3 | 10027 | 11.3 |
| 10 | PASS | — | 17 | 2 | 7890 | 9.5 |

### humaneval_sort_third / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 569 | 3.7 |
| 2 | PASS | — | 1 | 0 | 569 | 1.8 |
| 3 | PASS | — | 1 | 0 | 566 | 1.6 |
| 4 | PASS | — | 1 | 0 | 566 | 1.6 |
| 5 | PASS | — | 1 | 0 | 551 | 1.4 |
| 6 | PASS | — | 1 | 0 | 567 | 2.6 |
| 7 | PASS | ×1 | 1 | 0 | 569 | 1.8 |
| 8 | PASS | — | 1 | 0 | 569 | 1.6 |
| 9 | PASS | — | 1 | 0 | 569 | 1.6 |
| 10 | PASS | — | 1 | 0 | 577 | 1.6 |

### spider_concert_hall / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 6315 | 8.7 |
| 2 | PASS | — | 17 | 2 | 6216 | 9.1 |
| 3 | PASS | — | 17 | 2 | 6289 | 10.3 |
| 4 | PASS | — | 17 | 2 | 6173 | 9.6 |
| 5 | PASS | — | 17 | 2 | 6240 | 9.0 |
| 6 | PASS | ×1 | 21 | 3 | 8436 | 10.5 |
| 7 | PASS | — | 17 | 2 | 6209 | 7.7 |
| 8 | PASS | ×1 | 21 | 3 | 8098 | 8.6 |
| 9 | PASS | — | 17 | 2 | 6256 | 8.2 |
| 10 | PASS | ×1 | 17 | 2 | 6026 | 10.3 |

### spider_concert_hall / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 399 | 1.1 |
| 2 | PASS | — | 1 | 0 | 399 | 1.0 |
| 3 | PASS | — | 1 | 0 | 399 | 0.9 |
| 4 | PASS | — | 1 | 0 | 399 | 1.1 |
| 5 | PASS | — | 1 | 0 | 399 | 1.1 |
| 6 | PASS | — | 1 | 0 | 399 | 1.1 |
| 7 | PASS | — | 1 | 0 | 399 | 1.0 |
| 8 | PASS | — | 1 | 0 | 399 | 1.1 |
| 9 | PASS | — | 1 | 0 | 399 | 1.2 |
| 10 | PASS | — | 1 | 0 | 399 | 0.9 |

### spider_student_advisor / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 5675 | 7.5 |
| 2 | PASS | — | 17 | 2 | 5676 | 7.8 |
| 3 | PASS | ×1 | 17 | 2 | 5577 | 8.8 |
| 4 | PASS | ×1 | 21 | 3 | 7279 | 10.5 |
| 5 | PASS | — | 17 | 2 | 5767 | 9.3 |
| 6 | PASS | ×1 | 17 | 2 | 5607 | 7.6 |
| 7 | PASS | ×1 | 17 | 2 | 5492 | 9.0 |
| 8 | PASS | ×1 | 17 | 2 | 5607 | 9.5 |
| 9 | PASS | ×1 | 21 | 3 | 7303 | 13.0 |
| 10 | PASS | ×1 | 17 | 2 | 5677 | 12.1 |

### spider_student_advisor / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 341 | 0.9 |
| 2 | PASS | — | 1 | 0 | 341 | 1.4 |
| 3 | PASS | ×1 | 1 | 0 | 341 | 0.8 |
| 4 | PASS | — | 1 | 0 | 341 | 1.3 |
| 5 | PASS | — | 1 | 0 | 341 | 0.8 |
| 6 | PASS | — | 1 | 0 | 341 | 0.7 |
| 7 | PASS | ×1 | 1 | 0 | 341 | 0.7 |
| 8 | PASS | ×1 | 1 | 0 | 341 | 0.7 |
| 9 | PASS | — | 1 | 0 | 341 | 0.7 |
| 10 | PASS | ×1 | 1 | 0 | 341 | 0.7 |

### toolbench_weather_pipeline / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 7491 | 9.1 |
| 2 | PASS | ×1 | 17 | 2 | 7396 | 14.3 |
| 3 | PASS | — | 13 | 1 | 5848 | 18.5 |
| 4 | PASS | — | 17 | 2 | 7638 | 9.2 |
| 5 | PASS | ×1 | 21 | 3 | 9651 | 16.1 |
| 6 | PASS | — | 13 | 1 | 5698 | 8.4 |
| 7 | PASS | ×1 | 17 | 2 | 7487 | 10.7 |
| 8 | PASS | — | 13 | 1 | 5788 | 8.9 |
| 9 | PASS | — | 17 | 2 | 7558 | 13.4 |
| 10 | PASS | ×1 | 17 | 2 | 7679 | 10.6 |

### toolbench_weather_pipeline / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 547 | 1.2 |
| 2 | PASS | — | 1 | 0 | 547 | 1.0 |
| 3 | PASS | — | 1 | 0 | 547 | 1.1 |
| 4 | PASS | — | 1 | 0 | 547 | 1.6 |
| 5 | PASS | ×1 | 1 | 0 | 547 | 1.0 |
| 6 | PASS | — | 1 | 0 | 547 | 1.0 |
| 7 | PASS | ×1 | 1 | 0 | 547 | 1.0 |
| 8 | PASS | — | 1 | 0 | 547 | 1.0 |
| 9 | PASS | — | 1 | 0 | 547 | 1.3 |
| 10 | PASS | ×1 | 1 | 0 | 547 | 1.0 |

### humaneval_fib4 / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 8806 | 13.4 |
| 2 | PASS | — | 17 | 2 | 8799 | 10.0 |
| 3 | PASS | ×1 | 17 | 2 | 8808 | 11.8 |
| 4 | PASS | ×1 | 21 | 3 | 11731 | 12.4 |
| 5 | PASS | — | 17 | 2 | 8739 | 10.0 |
| 6 | PASS | — | 17 | 2 | 8752 | 10.0 |
| 7 | PASS | — | 17 | 2 | 8883 | 10.9 |
| 8 | PASS | — | 17 | 2 | 8823 | 12.0 |
| 9 | PASS | ×1 | 21 | 3 | 11756 | 14.0 |
| 10 | PASS | ×1 | 21 | 3 | 11608 | 12.1 |

### humaneval_fib4 / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 687 | 1.8 |
| 2 | PASS | — | 1 | 0 | 668 | 1.5 |
| 3 | PASS | — | 1 | 0 | 668 | 1.5 |
| 4 | PASS | — | 1 | 0 | 651 | 1.3 |
| 5 | PASS | — | 1 | 0 | 651 | 1.5 |
| 6 | PASS | — | 1 | 0 | 710 | 2.4 |
| 7 | PASS | — | 1 | 0 | 668 | 1.5 |
| 8 | PASS | — | 1 | 0 | 721 | 1.8 |
| 9 | PASS | — | 1 | 0 | 721 | 1.8 |
| 10 | PASS | ×1 | 1 | 0 | 669 | 1.4 |

### humaneval_derivative / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 6719 | 8.9 |
| 2 | PASS | — | 17 | 2 | 6686 | 9.9 |
| 3 | PASS | — | 17 | 2 | 6675 | 9.1 |
| 4 | PASS | — | 17 | 2 | 6722 | 9.4 |
| 5 | PASS | ×1 | 21 | 3 | 9058 | 10.5 |
| 6 | PASS | ×1 | 21 | 3 | 9148 | 12.5 |
| 7 | PASS | — | 17 | 2 | 6838 | 9.8 |
| 8 | PASS | — | 17 | 2 | 6813 | 10.7 |
| 9 | PASS | ×1 | 21 | 3 | 9364 | 10.6 |
| 10 | PASS | ×1 | 17 | 2 | 6971 | 9.7 |

### humaneval_derivative / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 488 | 1.2 |
| 2 | PASS | — | 1 | 0 | 595 | 1.5 |
| 3 | PASS | — | 1 | 0 | 488 | 1.3 |
| 4 | PASS | — | 1 | 0 | 488 | 1.0 |
| 5 | PASS | — | 1 | 0 | 611 | 3.6 |
| 6 | PASS | ×1 | 1 | 0 | 488 | 1.3 |
| 7 | PASS | — | 1 | 0 | 488 | 1.0 |
| 8 | PASS | — | 1 | 0 | 488 | 1.0 |
| 9 | PASS | ×1 | 1 | 0 | 488 | 2.9 |
| 10 | PASS | — | 1 | 0 | 488 | 0.9 |

### humaneval_circular_shift / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 7436 | 14.1 |
| 2 | PASS | ×1 | 21 | 3 | 9884 | 12.4 |
| 3 | PASS | ×1 | 21 | 3 | 9945 | 10.9 |
| 4 | PASS | — | 17 | 2 | 7342 | 12.4 |
| 5 | PASS | ×1 | 21 | 3 | 9863 | 11.1 |
| 6 | PASS | ×1 | 21 | 3 | 9492 | 10.5 |
| 7 | PASS | — | 17 | 2 | 7521 | 10.6 |
| 8 | PASS | — | 17 | 2 | 7468 | 10.0 |
| 9 | PASS | — | 17 | 2 | 7448 | 9.0 |
| 10 | PASS | ×1 | 21 | 3 | 10031 | 10.9 |

### humaneval_circular_shift / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 1193 | 4.3 |
| 2 | PASS | — | 1 | 0 | 1079 | 3.7 |
| 3 | PASS | — | 1 | 0 | 536 | 1.4 |
| 4 | PASS | — | 1 | 0 | 1178 | 4.2 |
| 5 | PASS | — | 1 | 0 | 536 | 1.1 |
| 6 | PASS | ×1 | 1 | 0 | 1079 | 3.9 |
| 7 | PASS | — | 1 | 0 | 536 | 1.2 |
| 8 | PASS | — | 1 | 0 | 536 | 1.3 |
| 9 | PASS | — | 1 | 0 | 536 | 1.1 |
| 10 | PASS | — | 1 | 0 | 1079 | 3.6 |

### spider_employee_manager / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 5948 | 7.2 |
| 2 | PASS | — | 17 | 2 | 5926 | 7.3 |
| 3 | PASS | — | 17 | 2 | 5943 | 8.3 |
| 4 | PASS | ×1 | 21 | 3 | 7738 | 8.9 |
| 5 | PASS | ×1 | 21 | 3 | 7713 | 8.0 |
| 6 | PASS | — | 21 | 3 | 7645 | 9.9 |
| 7 | PASS | ×1 | 21 | 3 | 7575 | 8.6 |
| 8 | PASS | — | 17 | 2 | 5937 | 7.5 |
| 9 | PASS | ×1 | 21 | 3 | 7797 | 8.8 |
| 10 | PASS | ×1 | 17 | 2 | 6011 | 7.8 |

### spider_employee_manager / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 403 | 0.9 |
| 2 | PASS | — | 1 | 0 | 403 | 1.0 |
| 3 | PASS | — | 1 | 0 | 403 | 0.9 |
| 4 | PASS | — | 1 | 0 | 403 | 1.1 |
| 5 | PASS | — | 1 | 0 | 405 | 1.0 |
| 6 | PASS | — | 1 | 0 | 403 | 0.7 |
| 7 | PASS | — | 1 | 0 | 405 | 1.0 |
| 8 | PASS | — | 1 | 0 | 403 | 0.9 |
| 9 | PASS | — | 1 | 0 | 405 | 1.6 |
| 10 | PASS | — | 1 | 0 | 405 | 0.7 |

### spider_department_budget / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 7692 | 9.4 |
| 2 | PASS | ×1 | 21 | 3 | 7641 | 9.1 |
| 3 | PASS | ×1 | 21 | 3 | 7666 | 9.0 |
| 4 | PASS | ×1 | 21 | 3 | 7720 | 10.9 |
| 5 | PASS | ×1 | 21 | 3 | 7933 | 12.4 |
| 6 | PASS | ×1 | 21 | 3 | 7696 | 12.7 |
| 7 | PASS | — | 17 | 2 | 6038 | 8.2 |
| 8 | PASS | — | 21 | 3 | 7648 | 8.5 |
| 9 | PASS | ×1 | 21 | 3 | 7714 | 8.0 |
| 10 | PASS | ×1 | 17 | 2 | 5854 | 7.8 |

### spider_department_budget / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 367 | 0.9 |
| 2 | PASS | — | 1 | 0 | 367 | 1.6 |
| 3 | PASS | — | 1 | 0 | 367 | 0.9 |
| 4 | PASS | ×1 | 1 | 0 | 367 | 0.9 |
| 5 | PASS | ×1 | 1 | 0 | 367 | 1.0 |
| 6 | PASS | ×1 | 1 | 0 | 367 | 0.8 |
| 7 | PASS | — | 1 | 0 | 367 | 1.0 |
| 8 | PASS | — | 1 | 0 | 367 | 1.0 |
| 9 | PASS | ×1 | 1 | 0 | 367 | 0.8 |
| 10 | PASS | — | 1 | 0 | 367 | 0.8 |

### spider_product_popularity / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 8387 | 10.2 |
| 2 | PASS | — | 17 | 2 | 6521 | 9.2 |
| 3 | PASS | ×1 | 21 | 3 | 8377 | 9.7 |
| 4 | PASS | ×1 | 17 | 2 | 6304 | 10.5 |
| 5 | PASS | — | 17 | 2 | 6287 | 8.8 |
| 6 | FAIL | — | 21 | 4 | 8339 | 9.8 |
| 7 | PASS | ×1 | 17 | 2 | 6203 | 11.7 |
| 8 | PASS | ×1 | 17 | 2 | 6320 | 8.8 |
| 9 | PASS | — | 17 | 2 | 6407 | 9.3 |
| 10 | PASS | — | 17 | 2 | 6135 | 9.9 |

### spider_product_popularity / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 391 | 0.9 |
| 2 | PASS | — | 1 | 0 | 391 | 0.8 |
| 3 | PASS | ×1 | 1 | 0 | 391 | 0.9 |
| 4 | PASS | — | 1 | 0 | 391 | 0.8 |
| 5 | PASS | — | 1 | 0 | 391 | 0.8 |
| 6 | PASS | — | 1 | 0 | 391 | 0.9 |
| 7 | PASS | — | 1 | 0 | 391 | 1.4 |
| 8 | PASS | — | 1 | 0 | 391 | 1.0 |
| 9 | PASS | — | 1 | 0 | 391 | 1.5 |
| 10 | PASS | — | 1 | 0 | 391 | 0.8 |

## Failures

**humaneval_has_close_elements / MCP**
- trial 3: ORACLE_FAIL [noise×1]
- trial 4: ORACLE_FAIL [noise×1]

**humaneval_sort_third / MCP**
- trial 7: ORACLE_FAIL [noise×1]

**spider_student_advisor / MCP**
- trial 3: ORACLE_FAIL [noise×1]
- trial 7: ORACLE_FAIL [noise×1]
- trial 8: ORACLE_FAIL [noise×1]
- trial 10: ORACLE_FAIL [noise×1]

**toolbench_weather_pipeline / MCP**
- trial 1: ORACLE_FAIL [noise×1]
- trial 5: ORACLE_FAIL [noise×1]
- trial 7: ORACLE_FAIL [noise×1]
- trial 10: ORACLE_FAIL [noise×1]

**humaneval_fib4 / MCP**
- trial 10: ORACLE_FAIL [noise×1]

**humaneval_derivative / MCP**
- trial 6: ORACLE_FAIL [noise×1]
- trial 9: ORACLE_FAIL [noise×1]

**humaneval_circular_shift / MCP**
- trial 6: ORACLE_FAIL [noise×1]

**spider_department_budget / MCP**
- trial 1: ORACLE_FAIL [noise×1]
- trial 4: ORACLE_FAIL [noise×1]
- trial 5: ORACLE_FAIL [noise×1]
- trial 6: ORACLE_FAIL [noise×1]
- trial 9: ORACLE_FAIL [noise×1]

**spider_product_popularity / ACP**
- trial 6: ABORTED [no noise]

**spider_product_popularity / MCP**
- trial 3: ORACLE_FAIL [noise×1]

