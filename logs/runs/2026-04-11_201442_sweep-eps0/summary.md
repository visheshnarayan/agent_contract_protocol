# Benchmark Run: 2026-04-11_201442_sweep-eps0

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-11_201442_sweep-eps0` |
| Date / Time | 2026-04-11 20:14:42 |
| Label | sweep-eps0 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 5 |
| Noise rate (ε) | 0.0 |
| Noise seed base | 42 (seed = base + trial_index) |
| ACP max retries | 3 |
| ACP max negotiation rounds | 3 |
| MCP max retries | 3 |
| MCP helper agent | True |
| MCP rule repair | True |
| Scenarios | `humaneval_has_close_elements`, `humaneval_sort_third`, `spider_concert_hall`, `spider_student_advisor`, `toolbench_weather_pipeline` |

## Task Completion Rate (TCR) — Overall

| Scenario | ACP TCR | MCP TCR | Δ (ACP − MCP) | Winner |
|---|---|---|---|---|
| `humaneval_has_close_elements` | 1.00 | 1.00 | +0.00 | Tied |
| `humaneval_sort_third` | 1.00 | 1.00 | +0.00 | Tied |
| `spider_concert_hall` | 1.00 | 1.00 | +0.00 | Tied |
| `spider_student_advisor` | 1.00 | 1.00 | +0.00 | Tied |
| `toolbench_weather_pipeline` | 1.00 | 1.00 | +0.00 | Tied |
| **Mean** | **1.00** | **1.00** | **+0.00** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 5 | 0 | 5 | — | 1.00 |
| `humaneval_has_close_elements` | MCP | 5 | 0 | 5 | — | 1.00 |
| `humaneval_sort_third` | ACP | 5 | 0 | 5 | — | 1.00 |
| `humaneval_sort_third` | MCP | 5 | 0 | 5 | — | 1.00 |
| `spider_concert_hall` | ACP | 5 | 0 | 5 | — | 1.00 |
| `spider_concert_hall` | MCP | 5 | 0 | 5 | — | 1.00 |
| `spider_student_advisor` | ACP | 5 | 0 | 5 | — | 1.00 |
| `spider_student_advisor` | MCP | 5 | 0 | 5 | — | 1.00 |
| `toolbench_weather_pipeline` | ACP | 5 | 0 | 5 | — | 1.00 |
| `toolbench_weather_pipeline` | MCP | 5 | 0 | 5 | — | 1.00 |

## Confusion Matrix

**TP** = committed + oracle passed  **FP** = committed + oracle failed (wrong answer committed — critical MCP risk)  **FN** = aborted + oracle would pass last output (Strictness Tax)  **TN** = aborted + oracle also fails (correct abort)

| Scenario | Protocol | TP | FP | FN | TN | Precision | Recall | FP Rate |
|---|---|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_has_close_elements` | MCP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_sort_third` | ACP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_sort_third` | MCP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_concert_hall` | ACP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_concert_hall` | MCP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_student_advisor` | ACP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_student_advisor` | MCP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `toolbench_weather_pipeline` | ACP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `toolbench_weather_pipeline` | MCP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 6777 | 7.6 |
| `humaneval_has_close_elements` | MCP | 1.00 | 1.0 | 0.0 | — | 472 | 1.1 |
| `humaneval_sort_third` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 7637 | 8.7 |
| `humaneval_sort_third` | MCP | 1.00 | 1.0 | 0.0 | — | 571 | 2.0 |
| `spider_concert_hall` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 6351 | 8.5 |
| `spider_concert_hall` | MCP | 1.00 | 1.0 | 0.0 | — | 399 | 1.0 |
| `spider_student_advisor` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 5644 | 7.3 |
| `spider_student_advisor` | MCP | 1.00 | 1.0 | 0.0 | — | 341 | 0.8 |
| `toolbench_weather_pipeline` | ACP | 1.00 | 13.0 | 1.0 | 1.0 | 5810 | 8.5 |
| `toolbench_weather_pipeline` | MCP | 1.00 | 1.0 | 0.0 | — | 547 | 1.2 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `humaneval_has_close_elements` | 6777 | 472 | 0.1× |
| `humaneval_sort_third` | 7637 | 571 | 0.1× |
| `spider_concert_hall` | 6351 | 399 | 0.1× |
| `spider_student_advisor` | 5644 | 341 | 0.1× |
| `toolbench_weather_pipeline` | 5810 | 547 | 0.1× |
| **Mean** | **6444** | **466** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### humaneval_has_close_elements / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 6766 | 7.2 |
| 2 | PASS | — | 17 | 2 | 6754 | 7.4 |
| 3 | PASS | — | 17 | 2 | 6797 | 7.7 |
| 4 | PASS | — | 17 | 2 | 6793 | 7.7 |
| 5 | PASS | — | 17 | 2 | 6773 | 7.9 |

### humaneval_has_close_elements / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 472 | 1.2 |
| 2 | PASS | — | 1 | 0 | 472 | 1.2 |
| 3 | PASS | — | 1 | 0 | 472 | 1.0 |
| 4 | PASS | — | 1 | 0 | 472 | 1.0 |
| 5 | PASS | — | 1 | 0 | 472 | 1.2 |

### humaneval_sort_third / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 7321 | 7.7 |
| 2 | PASS | — | 17 | 2 | 7929 | 9.3 |
| 3 | PASS | — | 17 | 2 | 7643 | 9.3 |
| 4 | PASS | — | 17 | 2 | 7500 | 8.2 |
| 5 | PASS | — | 17 | 2 | 7791 | 8.9 |

### humaneval_sort_third / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 566 | 1.6 |
| 2 | PASS | — | 1 | 0 | 577 | 1.6 |
| 3 | PASS | — | 1 | 0 | 569 | 1.7 |
| 4 | PASS | — | 1 | 0 | 566 | 1.5 |
| 5 | PASS | — | 1 | 0 | 577 | 3.6 |

### spider_concert_hall / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 6326 | 8.9 |
| 2 | PASS | — | 17 | 2 | 6432 | 8.6 |
| 3 | PASS | — | 17 | 2 | 6401 | 8.7 |
| 4 | PASS | — | 17 | 2 | 6225 | 8.3 |
| 5 | PASS | — | 17 | 2 | 6373 | 8.4 |

### spider_concert_hall / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 399 | 0.9 |
| 2 | PASS | — | 1 | 0 | 399 | 1.0 |
| 3 | PASS | — | 1 | 0 | 399 | 1.0 |
| 4 | PASS | — | 1 | 0 | 399 | 1.0 |
| 5 | PASS | — | 1 | 0 | 399 | 1.0 |

### spider_student_advisor / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 5682 | 8.0 |
| 2 | PASS | — | 17 | 2 | 5735 | 7.0 |
| 3 | PASS | — | 17 | 2 | 5537 | 7.4 |
| 4 | PASS | — | 17 | 2 | 5727 | 7.4 |
| 5 | PASS | — | 17 | 2 | 5539 | 6.8 |

### spider_student_advisor / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 341 | 0.8 |
| 2 | PASS | — | 1 | 0 | 341 | 0.7 |
| 3 | PASS | — | 1 | 0 | 341 | 0.9 |
| 4 | PASS | — | 1 | 0 | 341 | 0.7 |
| 5 | PASS | — | 1 | 0 | 341 | 0.7 |

### toolbench_weather_pipeline / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 13 | 1 | 5758 | 8.6 |
| 2 | PASS | — | 13 | 1 | 5713 | 7.7 |
| 3 | PASS | — | 13 | 1 | 5830 | 8.5 |
| 4 | PASS | — | 13 | 1 | 5913 | 8.5 |
| 5 | PASS | — | 13 | 1 | 5836 | 9.3 |

### toolbench_weather_pipeline / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 547 | 1.2 |
| 2 | PASS | — | 1 | 0 | 547 | 1.1 |
| 3 | PASS | — | 1 | 0 | 547 | 1.3 |
| 4 | PASS | — | 1 | 0 | 547 | 1.1 |
| 5 | PASS | — | 1 | 0 | 547 | 1.1 |

