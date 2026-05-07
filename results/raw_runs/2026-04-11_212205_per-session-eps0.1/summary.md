# Benchmark Run: 2026-04-11_212205_per-session-eps0.1

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-11_212205_per-session-eps0.1` |
| Date / Time | 2026-04-11 21:22:05 |
| Label | per-session-eps0.1 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 5 |
| Noise rate (ε) | 0.1 |
| Noise seed base | 42 (seed = base + trial_index) |
| ACP max retries | 3 |
| ACP max negotiation rounds | 3 |
| MCP max retries | 3 |
| MCP helper agent | True |
| MCP rule repair | True |
| Noise model | per_call |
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
| `humaneval_has_close_elements` | ACP | 5 | 3 | 2 | 1.00 | 1.00 |
| `humaneval_has_close_elements` | MCP | 5 | 1 | 4 | 1.00 | 1.00 |
| `humaneval_sort_third` | ACP | 5 | 3 | 2 | 1.00 | 1.00 |
| `humaneval_sort_third` | MCP | 5 | 1 | 4 | 1.00 | 1.00 |
| `spider_concert_hall` | ACP | 5 | 3 | 2 | 1.00 | 1.00 |
| `spider_concert_hall` | MCP | 5 | 1 | 4 | 1.00 | 1.00 |
| `spider_student_advisor` | ACP | 5 | 3 | 2 | 1.00 | 1.00 |
| `spider_student_advisor` | MCP | 5 | 1 | 4 | 1.00 | 1.00 |
| `toolbench_weather_pipeline` | ACP | 5 | 2 | 3 | 1.00 | 1.00 |
| `toolbench_weather_pipeline` | MCP | 5 | 1 | 4 | 1.00 | 1.00 |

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
| `humaneval_has_close_elements` | ACP | 1.00 | 17.8 | 2.2 | 2.2 | 7345 | 8.6 |
| `humaneval_has_close_elements` | MCP | 1.00 | 1.2 | 0.2 | — | 581 | 1.4 |
| `humaneval_sort_third` | ACP | 1.00 | 17.8 | 2.2 | 2.2 | 8198 | 9.3 |
| `humaneval_sort_third` | MCP | 1.00 | 1.2 | 0.2 | — | 702 | 1.7 |
| `spider_concert_hall` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 6306 | 8.7 |
| `spider_concert_hall` | MCP | 1.00 | 1.2 | 0.2 | — | 488 | 1.3 |
| `spider_student_advisor` | ACP | 1.00 | 17.8 | 2.2 | 2.2 | 5998 | 7.6 |
| `spider_student_advisor` | MCP | 1.00 | 1.2 | 0.2 | — | 414 | 0.9 |
| `toolbench_weather_pipeline` | ACP | 1.00 | 14.6 | 1.4 | 1.4 | 6561 | 9.7 |
| `toolbench_weather_pipeline` | MCP | 1.00 | 1.2 | 0.2 | — | 666 | 1.4 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `humaneval_has_close_elements` | 7345 | 581 | 0.1× |
| `humaneval_sort_third` | 8198 | 702 | 0.1× |
| `spider_concert_hall` | 6306 | 488 | 0.1× |
| `spider_student_advisor` | 5998 | 414 | 0.1× |
| `toolbench_weather_pipeline` | 6561 | 666 | 0.1× |
| **Mean** | **6882** | **570** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### humaneval_has_close_elements / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 9079 | 8.7 |
| 2 | PASS | ×1 | 17 | 2 | 6743 | 9.3 |
| 3 | PASS | — | 17 | 2 | 6815 | 7.6 |
| 4 | PASS | ×1 | 17 | 2 | 6777 | 7.5 |
| 5 | PASS | — | 17 | 2 | 7310 | 9.7 |

### humaneval_has_close_elements / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 472 | 0.9 |
| 2 | PASS | ×1 | 2 | 1 | 1016 | 2.2 |
| 3 | PASS | — | 1 | 0 | 472 | 1.0 |
| 4 | PASS | — | 1 | 0 | 472 | 1.3 |
| 5 | PASS | — | 1 | 0 | 472 | 1.4 |

### humaneval_sort_third / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 7810 | 9.7 |
| 2 | PASS | ×2 | 21 | 3 | 10365 | 9.5 |
| 3 | PASS | — | 17 | 2 | 7833 | 8.9 |
| 4 | PASS | ×1 | 17 | 2 | 7537 | 8.7 |
| 5 | PASS | — | 17 | 2 | 7447 | 9.8 |

### humaneval_sort_third / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 566 | 1.6 |
| 2 | PASS | ×1 | 2 | 1 | 1244 | 2.5 |
| 3 | PASS | — | 1 | 0 | 577 | 1.5 |
| 4 | PASS | — | 1 | 0 | 556 | 1.5 |
| 5 | PASS | — | 1 | 0 | 567 | 1.5 |

### spider_concert_hall / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 6335 | 8.3 |
| 2 | PASS | ×1 | 17 | 2 | 6244 | 8.4 |
| 3 | PASS | — | 17 | 2 | 6361 | 9.1 |
| 4 | PASS | ×1 | 17 | 2 | 6332 | 9.2 |
| 5 | PASS | — | 17 | 2 | 6257 | 8.3 |

### spider_concert_hall / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 399 | 1.6 |
| 2 | PASS | ×1 | 2 | 1 | 842 | 1.9 |
| 3 | PASS | — | 1 | 0 | 399 | 0.9 |
| 4 | PASS | — | 1 | 0 | 399 | 1.1 |
| 5 | PASS | — | 1 | 0 | 399 | 0.9 |

### spider_student_advisor / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 5712 | 8.2 |
| 2 | PASS | ×2 | 21 | 3 | 7420 | 8.8 |
| 3 | PASS | — | 17 | 2 | 5548 | 6.6 |
| 4 | PASS | ×1 | 17 | 2 | 5600 | 7.0 |
| 5 | PASS | — | 17 | 2 | 5712 | 7.5 |

### spider_student_advisor / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 341 | 0.9 |
| 2 | PASS | ×1 | 2 | 1 | 708 | 1.3 |
| 3 | PASS | — | 1 | 0 | 341 | 0.7 |
| 4 | PASS | — | 1 | 0 | 341 | 0.9 |
| 5 | PASS | — | 1 | 0 | 341 | 0.8 |

### toolbench_weather_pipeline / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 7657 | 10.9 |
| 2 | PASS | ×1 | 17 | 2 | 7532 | 9.6 |
| 3 | PASS | — | 13 | 1 | 5925 | 8.7 |
| 4 | PASS | — | 13 | 1 | 5834 | 9.6 |
| 5 | PASS | — | 13 | 1 | 5858 | 9.6 |

### toolbench_weather_pipeline / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 547 | 1.2 |
| 2 | PASS | ×1 | 2 | 1 | 1138 | 2.0 |
| 3 | PASS | — | 1 | 0 | 550 | 1.3 |
| 4 | PASS | — | 1 | 0 | 547 | 1.3 |
| 5 | PASS | — | 1 | 0 | 547 | 1.2 |

