# Benchmark Run: 2026-04-11_230410_v2-ps-eps0.1

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-11_230410_v2-ps-eps0.1` |
| Date / Time | 2026-04-11 23:04:10 |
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
| `humaneval_has_close_elements` | ACP | 10 | 1 | 9 | 1.00 | 1.00 |
| `humaneval_has_close_elements` | MCP | 10 | 0 | 10 | — | 1.00 |
| `humaneval_sort_third` | ACP | 10 | 2 | 8 | 1.00 | 1.00 |
| `humaneval_sort_third` | MCP | 10 | 0 | 10 | — | 1.00 |
| `spider_concert_hall` | ACP | 10 | 5 | 5 | 1.00 | 1.00 |
| `spider_concert_hall` | MCP | 10 | 1 | 9 | 1.00 | 1.00 |
| `spider_student_advisor` | ACP | 10 | 3 | 7 | 1.00 | 1.00 |
| `spider_student_advisor` | MCP | 10 | 2 | 8 | 1.00 | 1.00 |
| `toolbench_weather_pipeline` | ACP | 10 | 2 | 8 | 1.00 | 1.00 |
| `toolbench_weather_pipeline` | MCP | 10 | 1 | 9 | 1.00 | 1.00 |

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

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 1.00 | 17.4 | 2.1 | 2.1 | 7098 | 8.5 |
| `humaneval_has_close_elements` | MCP | 1.00 | 1.0 | 0.0 | — | 472 | 1.1 |
| `humaneval_sort_third` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 7704 | 9.3 |
| `humaneval_sort_third` | MCP | 1.00 | 1.0 | 0.0 | — | 568 | 1.5 |
| `spider_concert_hall` | ACP | 1.00 | 18.2 | 2.3 | 2.3 | 6932 | 9.1 |
| `spider_concert_hall` | MCP | 1.00 | 1.0 | 0.0 | — | 399 | 1.0 |
| `spider_student_advisor` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 5691 | 7.8 |
| `spider_student_advisor` | MCP | 1.00 | 1.1 | 0.1 | — | 374 | 0.9 |
| `toolbench_weather_pipeline` | ACP | 1.00 | 14.2 | 1.3 | 1.3 | 6353 | 8.7 |
| `toolbench_weather_pipeline` | MCP | 1.00 | 1.0 | 0.0 | — | 548 | 1.2 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `humaneval_has_close_elements` | 7098 | 472 | 0.1× |
| `humaneval_sort_third` | 7704 | 568 | 0.1× |
| `spider_concert_hall` | 6932 | 399 | 0.1× |
| `spider_student_advisor` | 5691 | 374 | 0.1× |
| `toolbench_weather_pipeline` | 6353 | 548 | 0.1× |
| **Mean** | **6756** | **472** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### humaneval_has_close_elements / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 6726 | 7.9 |
| 2 | PASS | ×1 | 21 | 3 | 9077 | 8.9 |
| 3 | PASS | — | 17 | 2 | 6787 | 7.5 |
| 4 | PASS | — | 17 | 2 | 6840 | 9.4 |
| 5 | PASS | — | 17 | 2 | 6805 | 7.9 |
| 6 | PASS | — | 17 | 2 | 6792 | 8.4 |
| 7 | PASS | — | 17 | 2 | 7530 | 12.1 |
| 8 | PASS | — | 17 | 2 | 6856 | 8.7 |
| 9 | PASS | — | 17 | 2 | 6803 | 7.3 |
| 10 | PASS | — | 17 | 2 | 6764 | 7.0 |

### humaneval_has_close_elements / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 472 | 1.1 |
| 2 | PASS | — | 1 | 0 | 472 | 1.7 |
| 3 | PASS | — | 1 | 0 | 472 | 0.9 |
| 4 | PASS | — | 1 | 0 | 472 | 0.9 |
| 5 | PASS | — | 1 | 0 | 472 | 0.9 |
| 6 | PASS | — | 1 | 0 | 472 | 1.0 |
| 7 | PASS | — | 1 | 0 | 472 | 0.9 |
| 8 | PASS | — | 1 | 0 | 472 | 1.1 |
| 9 | PASS | — | 1 | 0 | 472 | 1.1 |
| 10 | PASS | — | 1 | 0 | 472 | 1.4 |

### humaneval_sort_third / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 7449 | 8.9 |
| 2 | PASS | ×1 | 17 | 2 | 7660 | 9.9 |
| 3 | PASS | — | 17 | 2 | 7809 | 10.0 |
| 4 | PASS | — | 17 | 2 | 7440 | 9.4 |
| 5 | PASS | — | 17 | 2 | 7885 | 9.0 |
| 6 | PASS | — | 17 | 2 | 7816 | 8.7 |
| 7 | PASS | — | 17 | 2 | 7716 | 8.8 |
| 8 | PASS | — | 17 | 2 | 7917 | 9.7 |
| 9 | PASS | ×1 | 17 | 2 | 7726 | 9.3 |
| 10 | PASS | — | 17 | 2 | 7620 | 9.2 |

### humaneval_sort_third / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 569 | 1.4 |
| 2 | PASS | — | 1 | 0 | 566 | 1.5 |
| 3 | PASS | — | 1 | 0 | 566 | 1.7 |
| 4 | PASS | — | 1 | 0 | 576 | 1.5 |
| 5 | PASS | — | 1 | 0 | 566 | 1.6 |
| 6 | PASS | — | 1 | 0 | 566 | 1.4 |
| 7 | PASS | — | 1 | 0 | 566 | 1.7 |
| 8 | PASS | — | 1 | 0 | 566 | 1.6 |
| 9 | PASS | — | 1 | 0 | 577 | 1.4 |
| 10 | PASS | — | 1 | 0 | 566 | 1.5 |

### spider_concert_hall / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 9329 | 11.9 |
| 2 | PASS | ×1 | 17 | 2 | 6220 | 8.2 |
| 3 | PASS | ×1 | 21 | 3 | 8152 | 8.9 |
| 4 | PASS | — | 17 | 2 | 6335 | 9.3 |
| 5 | PASS | — | 17 | 2 | 6430 | 9.4 |
| 6 | PASS | — | 17 | 2 | 6219 | 7.7 |
| 7 | PASS | ×1 | 21 | 3 | 8007 | 8.7 |
| 8 | PASS | — | 17 | 2 | 6304 | 8.2 |
| 9 | PASS | ×1 | 17 | 2 | 6134 | 8.0 |
| 10 | PASS | — | 17 | 2 | 6188 | 10.3 |

### spider_concert_hall / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 399 | 0.8 |
| 2 | PASS | ×1 | 1 | 0 | 399 | 1.0 |
| 3 | PASS | — | 1 | 0 | 399 | 0.9 |
| 4 | PASS | — | 1 | 0 | 399 | 0.9 |
| 5 | PASS | — | 1 | 0 | 399 | 0.9 |
| 6 | PASS | — | 1 | 0 | 399 | 0.9 |
| 7 | PASS | — | 1 | 0 | 399 | 1.1 |
| 8 | PASS | — | 1 | 0 | 399 | 0.9 |
| 9 | PASS | — | 1 | 0 | 399 | 1.2 |
| 10 | PASS | — | 1 | 0 | 399 | 1.3 |

### spider_student_advisor / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 5597 | 7.4 |
| 2 | PASS | ×1 | 17 | 2 | 5519 | 7.0 |
| 3 | PASS | — | 17 | 2 | 5697 | 7.9 |
| 4 | PASS | — | 17 | 2 | 5729 | 8.9 |
| 5 | PASS | — | 17 | 2 | 5698 | 7.7 |
| 6 | PASS | — | 13 | 1 | 4230 | 6.5 |
| 7 | PASS | — | 17 | 2 | 5697 | 7.9 |
| 8 | PASS | ×1 | 21 | 3 | 7187 | 8.5 |
| 9 | PASS | — | 17 | 2 | 5754 | 8.0 |
| 10 | PASS | — | 17 | 2 | 5801 | 7.9 |

### spider_student_advisor / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 341 | 0.7 |
| 2 | PASS | ×1 | 2 | 1 | 673 | 1.4 |
| 3 | PASS | — | 1 | 0 | 341 | 0.9 |
| 4 | PASS | — | 1 | 0 | 341 | 0.9 |
| 5 | PASS | — | 1 | 0 | 341 | 0.8 |
| 6 | PASS | — | 1 | 0 | 341 | 0.8 |
| 7 | PASS | — | 1 | 0 | 341 | 0.7 |
| 8 | PASS | — | 1 | 0 | 341 | 0.7 |
| 9 | PASS | — | 1 | 0 | 341 | 0.9 |
| 10 | PASS | — | 1 | 0 | 341 | 0.8 |

### toolbench_weather_pipeline / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 13 | 1 | 5934 | 9.1 |
| 2 | PASS | — | 13 | 1 | 5787 | 8.1 |
| 3 | PASS | — | 17 | 2 | 7590 | 9.2 |
| 4 | PASS | — | 13 | 1 | 5797 | 8.5 |
| 5 | PASS | ×1 | 17 | 2 | 7415 | 8.0 |
| 6 | PASS | — | 13 | 1 | 5845 | 8.0 |
| 7 | PASS | — | 13 | 1 | 5776 | 8.6 |
| 8 | PASS | — | 17 | 2 | 7703 | 9.8 |
| 9 | PASS | — | 13 | 1 | 5818 | 9.2 |
| 10 | PASS | ×1 | 13 | 1 | 5869 | 9.0 |

### toolbench_weather_pipeline / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 547 | 1.1 |
| 2 | PASS | — | 1 | 0 | 547 | 1.0 |
| 3 | PASS | — | 1 | 0 | 547 | 1.0 |
| 4 | PASS | — | 1 | 0 | 555 | 1.7 |
| 5 | PASS | — | 1 | 0 | 550 | 1.4 |
| 6 | PASS | — | 1 | 0 | 547 | 1.2 |
| 7 | PASS | — | 1 | 0 | 547 | 1.0 |
| 8 | PASS | — | 1 | 0 | 547 | 1.8 |
| 9 | PASS | — | 1 | 0 | 547 | 1.1 |
| 10 | PASS | ×1 | 1 | 0 | 547 | 1.0 |

