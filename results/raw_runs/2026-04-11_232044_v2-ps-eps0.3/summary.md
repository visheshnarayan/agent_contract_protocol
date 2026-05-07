# Benchmark Run: 2026-04-11_232044_v2-ps-eps0.3

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-11_232044_v2-ps-eps0.3` |
| Date / Time | 2026-04-11 23:20:44 |
| Label | v2-ps-eps0.3 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 10 |
| Noise rate (ε) | 0.3 |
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
| `toolbench_weather_pipeline` | 1.00 | 0.90 | +0.10 | **ACP** |
| **Mean** | **1.00** | **0.98** | **+0.02** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 10 | 7 | 3 | 1.00 | 1.00 |
| `humaneval_has_close_elements` | MCP | 10 | 3 | 7 | 1.00 | 1.00 |
| `humaneval_sort_third` | ACP | 10 | 6 | 4 | 1.00 | 1.00 |
| `humaneval_sort_third` | MCP | 10 | 3 | 7 | 1.00 | 1.00 |
| `spider_concert_hall` | ACP | 10 | 5 | 5 | 1.00 | 1.00 |
| `spider_concert_hall` | MCP | 10 | 3 | 7 | 1.00 | 1.00 |
| `spider_student_advisor` | ACP | 10 | 6 | 4 | 1.00 | 1.00 |
| `spider_student_advisor` | MCP | 10 | 2 | 8 | 1.00 | 1.00 |
| `toolbench_weather_pipeline` | ACP | 10 | 8 | 2 | 1.00 | 1.00 |
| `toolbench_weather_pipeline` | MCP | 10 | 4 | 6 | 1.00 | 1.00 |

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

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 1.00 | 17.8 | 2.2 | 2.2 | 7287 | 8.3 |
| `humaneval_has_close_elements` | MCP | 1.00 | 1.1 | 0.1 | — | 521 | 1.3 |
| `humaneval_sort_third` | ACP | 1.00 | 17.8 | 2.2 | 2.2 | 8282 | 9.6 |
| `humaneval_sort_third` | MCP | 1.00 | 1.0 | 0.0 | — | 564 | 2.0 |
| `spider_concert_hall` | ACP | 1.00 | 17.4 | 2.1 | 2.1 | 6554 | 8.7 |
| `spider_concert_hall` | MCP | 1.00 | 1.2 | 0.2 | — | 481 | 1.2 |
| `spider_student_advisor` | ACP | 1.00 | 16.6 | 1.9 | 1.9 | 5556 | 7.4 |
| `spider_student_advisor` | MCP | 1.00 | 1.2 | 0.2 | — | 409 | 1.1 |
| `toolbench_weather_pipeline` | ACP | 1.00 | 15.4 | 1.6 | 1.6 | 7019 | 9.7 |
| `toolbench_weather_pipeline` | MCP | 0.90 | 1.2 | 0.2 | — | 655 | 1.7 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `humaneval_has_close_elements` | 7287 | 521 | 0.1× |
| `humaneval_sort_third` | 8282 | 564 | 0.1× |
| `spider_concert_hall` | 6554 | 481 | 0.1× |
| `spider_student_advisor` | 5556 | 409 | 0.1× |
| `toolbench_weather_pipeline` | 7019 | 655 | 0.1× |
| **Mean** | **6940** | **526** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### humaneval_has_close_elements / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 6737 | 8.3 |
| 2 | PASS | ×1 | 21 | 3 | 9017 | 9.8 |
| 3 | PASS | ×1 | 17 | 2 | 6797 | 7.7 |
| 4 | PASS | ×1 | 17 | 2 | 6878 | 7.7 |
| 5 | PASS | ×1 | 17 | 2 | 6829 | 7.5 |
| 6 | PASS | — | 17 | 2 | 6786 | 7.6 |
| 7 | PASS | ×1 | 17 | 2 | 6787 | 8.3 |
| 8 | PASS | — | 17 | 2 | 7265 | 9.0 |
| 9 | PASS | ×1 | 21 | 3 | 9000 | 9.0 |
| 10 | PASS | — | 17 | 2 | 6774 | 8.2 |

### humaneval_has_close_elements / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 2 | 1 | 962 | 1.9 |
| 2 | PASS | — | 1 | 0 | 472 | 1.1 |
| 3 | PASS | ×1 | 1 | 0 | 472 | 2.0 |
| 4 | PASS | ×1 | 1 | 0 | 472 | 1.1 |
| 5 | PASS | — | 1 | 0 | 472 | 1.3 |
| 6 | PASS | — | 1 | 0 | 472 | 1.1 |
| 7 | PASS | — | 1 | 0 | 472 | 1.0 |
| 8 | PASS | — | 1 | 0 | 472 | 1.0 |
| 9 | PASS | — | 1 | 0 | 472 | 1.0 |
| 10 | PASS | — | 1 | 0 | 472 | 1.2 |

### humaneval_sort_third / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 7916 | 9.3 |
| 2 | PASS | ×1 | 17 | 2 | 7601 | 9.7 |
| 3 | PASS | — | 17 | 2 | 7667 | 8.2 |
| 4 | PASS | ×1 | 21 | 3 | 11509 | 12.9 |
| 5 | PASS | — | 17 | 2 | 7577 | 8.1 |
| 6 | PASS | ×1 | 21 | 3 | 9814 | 10.0 |
| 7 | PASS | ×1 | 17 | 2 | 7889 | 10.1 |
| 8 | PASS | — | 17 | 2 | 7548 | 9.4 |
| 9 | PASS | ×1 | 17 | 2 | 7699 | 8.7 |
| 10 | PASS | — | 17 | 2 | 7595 | 9.8 |

### humaneval_sort_third / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 566 | 2.4 |
| 2 | PASS | — | 1 | 0 | 567 | 4.1 |
| 3 | PASS | — | 1 | 0 | 566 | 2.1 |
| 4 | PASS | — | 1 | 0 | 566 | 1.5 |
| 5 | PASS | — | 1 | 0 | 550 | 1.7 |
| 6 | PASS | — | 1 | 0 | 571 | 1.5 |
| 7 | PASS | ×1 | 1 | 0 | 567 | 1.4 |
| 8 | PASS | — | 1 | 0 | 569 | 1.5 |
| 9 | PASS | ×1 | 1 | 0 | 551 | 1.6 |
| 10 | PASS | — | 1 | 0 | 567 | 1.7 |

### spider_concert_hall / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 6155 | 8.5 |
| 2 | PASS | — | 17 | 2 | 6357 | 8.1 |
| 3 | PASS | — | 17 | 2 | 6223 | 8.3 |
| 4 | PASS | — | 17 | 2 | 6243 | 7.4 |
| 5 | PASS | — | 17 | 2 | 6176 | 7.3 |
| 6 | PASS | — | 17 | 2 | 6140 | 7.6 |
| 7 | PASS | ×1 | 17 | 2 | 6159 | 8.6 |
| 8 | PASS | ×1 | 17 | 2 | 6233 | 8.5 |
| 9 | PASS | ×1 | 21 | 3 | 9443 | 13.7 |
| 10 | PASS | ×1 | 17 | 2 | 6412 | 9.0 |

### spider_concert_hall / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 2 | 1 | 779 | 2.1 |
| 2 | PASS | — | 1 | 0 | 399 | 1.1 |
| 3 | PASS | — | 1 | 0 | 399 | 1.1 |
| 4 | PASS | — | 1 | 0 | 399 | 0.9 |
| 5 | PASS | — | 1 | 0 | 399 | 1.1 |
| 6 | PASS | — | 1 | 0 | 399 | 0.9 |
| 7 | PASS | — | 1 | 0 | 399 | 1.0 |
| 8 | PASS | ×1 | 1 | 0 | 399 | 1.0 |
| 9 | PASS | — | 1 | 0 | 399 | 0.9 |
| 10 | PASS | ×1 | 2 | 1 | 842 | 1.8 |

### spider_student_advisor / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 5459 | 6.5 |
| 2 | PASS | ×1 | 17 | 2 | 5755 | 7.7 |
| 3 | PASS | — | 17 | 2 | 5771 | 7.9 |
| 4 | PASS | ×1 | 17 | 2 | 5600 | 6.9 |
| 5 | PASS | ×1 | 21 | 3 | 7474 | 8.7 |
| 6 | PASS | — | 13 | 1 | 4287 | 6.1 |
| 7 | PASS | — | 17 | 2 | 5678 | 7.6 |
| 8 | PASS | ×1 | 17 | 2 | 5617 | 7.3 |
| 9 | PASS | ×1 | 17 | 2 | 5699 | 9.0 |
| 10 | PASS | — | 13 | 1 | 4220 | 6.1 |

### spider_student_advisor / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 341 | 0.7 |
| 2 | PASS | — | 1 | 0 | 341 | 1.1 |
| 3 | PASS | — | 1 | 0 | 341 | 0.7 |
| 4 | PASS | ×1 | 2 | 1 | 678 | 1.5 |
| 5 | PASS | — | 1 | 0 | 341 | 0.7 |
| 6 | PASS | — | 1 | 0 | 341 | 1.4 |
| 7 | PASS | — | 1 | 0 | 341 | 0.9 |
| 8 | PASS | — | 1 | 0 | 341 | 1.1 |
| 9 | PASS | ×1 | 2 | 1 | 685 | 1.8 |
| 10 | PASS | — | 1 | 0 | 341 | 0.8 |

### toolbench_weather_pipeline / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 7734 | 9.9 |
| 2 | PASS | ×1 | 17 | 2 | 7690 | 10.3 |
| 3 | PASS | ×1 | 13 | 1 | 5779 | 10.1 |
| 4 | PASS | ×1 | 17 | 2 | 7616 | 10.0 |
| 5 | PASS | ×1 | 17 | 2 | 7532 | 9.0 |
| 6 | PASS | ×1 | 17 | 2 | 7517 | 9.1 |
| 7 | PASS | ×1 | 13 | 1 | 5701 | 8.3 |
| 8 | PASS | — | 13 | 1 | 5693 | 8.6 |
| 9 | PASS | ×1 | 17 | 2 | 9023 | 13.6 |
| 10 | PASS | — | 13 | 1 | 5905 | 8.3 |

### toolbench_weather_pipeline / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 547 | 1.1 |
| 2 | PASS | ×1 | 2 | 1 | 1098 | 2.5 |
| 3 | PASS | ×1 | 1 | 0 | 547 | 1.0 |
| 4 | PASS | — | 1 | 0 | 547 | 1.3 |
| 5 | PASS | ×1 | 2 | 1 | 1074 | 3.0 |
| 6 | PASS | — | 1 | 0 | 547 | 1.1 |
| 7 | PASS | — | 1 | 0 | 547 | 2.3 |
| 8 | PASS | — | 1 | 0 | 547 | 1.0 |
| 9 | PASS | — | 1 | 0 | 547 | 1.9 |
| 10 | PASS | — | 1 | 0 | 547 | 1.8 |

## Failures

**toolbench_weather_pipeline / MCP**
- trial 1: ORACLE_FAIL [noise×1]

