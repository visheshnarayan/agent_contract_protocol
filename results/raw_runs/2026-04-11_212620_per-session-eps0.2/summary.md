# Benchmark Run: 2026-04-11_212620_per-session-eps0.2

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-11_212620_per-session-eps0.2` |
| Date / Time | 2026-04-11 21:26:20 |
| Label | per-session-eps0.2 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 5 |
| Noise rate (ε) | 0.2 |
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
| `humaneval_has_close_elements` | ACP | 1.00 | 17.8 | 2.2 | 2.2 | 7377 | 8.7 |
| `humaneval_has_close_elements` | MCP | 1.00 | 1.2 | 0.2 | — | 581 | 1.4 |
| `humaneval_sort_third` | ACP | 1.00 | 18.6 | 2.4 | 2.4 | 8958 | 11.7 |
| `humaneval_sort_third` | MCP | 1.00 | 1.2 | 0.2 | — | 704 | 1.8 |
| `spider_concert_hall` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 6282 | 11.4 |
| `spider_concert_hall` | MCP | 1.00 | 1.2 | 0.2 | — | 488 | 1.4 |
| `spider_student_advisor` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 5666 | 7.3 |
| `spider_student_advisor` | MCP | 1.00 | 1.2 | 0.2 | — | 414 | 1.0 |
| `toolbench_weather_pipeline` | ACP | 1.00 | 15.4 | 1.6 | 1.6 | 6850 | 8.8 |
| `toolbench_weather_pipeline` | MCP | 1.00 | 1.2 | 0.2 | — | 665 | 1.4 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `humaneval_has_close_elements` | 7377 | 581 | 0.1× |
| `humaneval_sort_third` | 8958 | 704 | 0.1× |
| `spider_concert_hall` | 6282 | 488 | 0.1× |
| `spider_student_advisor` | 5666 | 414 | 0.1× |
| `toolbench_weather_pipeline` | 6850 | 665 | 0.1× |
| **Mean** | **7027** | **570** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### humaneval_has_close_elements / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 9073 | 8.9 |
| 2 | PASS | ×1 | 17 | 2 | 6819 | 9.2 |
| 3 | PASS | — | 17 | 2 | 6782 | 8.6 |
| 4 | PASS | ×1 | 17 | 2 | 6798 | 7.7 |
| 5 | PASS | — | 17 | 2 | 7411 | 9.2 |

### humaneval_has_close_elements / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 472 | 1.0 |
| 2 | PASS | ×1 | 2 | 1 | 1016 | 2.2 |
| 3 | PASS | — | 1 | 0 | 472 | 0.9 |
| 4 | PASS | — | 1 | 0 | 472 | 2.0 |
| 5 | PASS | — | 1 | 0 | 472 | 1.1 |

### humaneval_sort_third / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 10828 | 10.5 |
| 2 | PASS | ×2 | 21 | 3 | 11092 | 11.2 |
| 3 | PASS | — | 17 | 2 | 7858 | 9.2 |
| 4 | PASS | ×1 | 17 | 2 | 7903 | 19.2 |
| 5 | PASS | — | 17 | 2 | 7110 | 8.2 |

### humaneval_sort_third / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 566 | 1.7 |
| 2 | PASS | ×1 | 2 | 1 | 1238 | 2.9 |
| 3 | PASS | — | 1 | 0 | 577 | 1.5 |
| 4 | PASS | — | 1 | 0 | 566 | 1.5 |
| 5 | PASS | — | 1 | 0 | 571 | 1.4 |

### spider_concert_hall / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 6318 | 23.9 |
| 2 | PASS | ×1 | 17 | 2 | 6221 | 8.1 |
| 3 | PASS | — | 17 | 2 | 6200 | 7.8 |
| 4 | PASS | ×1 | 17 | 2 | 6429 | 7.9 |
| 5 | PASS | — | 17 | 2 | 6240 | 9.3 |

### spider_concert_hall / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 399 | 1.0 |
| 2 | PASS | ×1 | 2 | 1 | 842 | 2.5 |
| 3 | PASS | — | 1 | 0 | 399 | 1.1 |
| 4 | PASS | — | 1 | 0 | 399 | 1.1 |
| 5 | PASS | — | 1 | 0 | 399 | 1.1 |

### spider_student_advisor / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 5712 | 7.3 |
| 2 | PASS | ×1 | 17 | 2 | 5696 | 6.8 |
| 3 | PASS | — | 17 | 2 | 5758 | 7.9 |
| 4 | PASS | ×1 | 17 | 2 | 5547 | 7.5 |
| 5 | PASS | — | 17 | 2 | 5617 | 6.9 |

### spider_student_advisor / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 341 | 0.8 |
| 2 | PASS | ×1 | 2 | 1 | 708 | 1.5 |
| 3 | PASS | — | 1 | 0 | 341 | 0.9 |
| 4 | PASS | — | 1 | 0 | 341 | 0.8 |
| 5 | PASS | — | 1 | 0 | 341 | 1.0 |

### toolbench_weather_pipeline / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 7464 | 9.1 |
| 2 | PASS | ×1 | 17 | 2 | 7783 | 9.8 |
| 3 | PASS | — | 13 | 1 | 5703 | 8.0 |
| 4 | PASS | — | 13 | 1 | 5651 | 7.9 |
| 5 | PASS | — | 17 | 2 | 7650 | 9.0 |

### toolbench_weather_pipeline / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 545 | 1.1 |
| 2 | PASS | ×1 | 2 | 1 | 1138 | 2.4 |
| 3 | PASS | — | 1 | 0 | 547 | 1.0 |
| 4 | PASS | — | 1 | 0 | 547 | 1.1 |
| 5 | PASS | — | 1 | 0 | 547 | 1.3 |

