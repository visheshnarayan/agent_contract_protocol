# Benchmark Run: 2026-04-11_205853_sweep-eps0.3

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-11_205853_sweep-eps0.3` |
| Date / Time | 2026-04-11 20:58:53 |
| Label | sweep-eps0.3 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 5 |
| Noise rate (ε) | 0.3 |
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
| `humaneval_has_close_elements` | 0.80 | 1.00 | -0.20 | **MCP** |
| `humaneval_sort_third` | 0.60 | 1.00 | -0.40 | **MCP** |
| `spider_concert_hall` | 1.00 | 1.00 | +0.00 | Tied |
| `spider_student_advisor` | 0.80 | 1.00 | -0.20 | **MCP** |
| `toolbench_weather_pipeline` | 0.80 | 0.80 | +0.00 | Tied |
| **Mean** | **0.80** | **0.96** | **-0.16** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 5 | 3 | 2 | 0.67 | 1.00 |
| `humaneval_has_close_elements` | MCP | 5 | 2 | 3 | 1.00 | 1.00 |
| `humaneval_sort_third` | ACP | 5 | 3 | 2 | 0.33 | 1.00 |
| `humaneval_sort_third` | MCP | 5 | 2 | 3 | 1.00 | 1.00 |
| `spider_concert_hall` | ACP | 5 | 3 | 2 | 1.00 | 1.00 |
| `spider_concert_hall` | MCP | 5 | 2 | 3 | 1.00 | 1.00 |
| `spider_student_advisor` | ACP | 5 | 3 | 2 | 0.67 | 1.00 |
| `spider_student_advisor` | MCP | 5 | 2 | 3 | 1.00 | 1.00 |
| `toolbench_weather_pipeline` | ACP | 5 | 3 | 2 | 0.67 | 1.00 |
| `toolbench_weather_pipeline` | MCP | 5 | 2 | 3 | 1.00 | 1.00 |

## Confusion Matrix

**TP** = committed + oracle passed  **FP** = committed + oracle failed (wrong answer committed — critical MCP risk)  **FN** = aborted + oracle would pass last output (Strictness Tax)  **TN** = aborted + oracle also fails (correct abort)

| Scenario | Protocol | TP | FP | FN | TN | Precision | Recall | FP Rate |
|---|---|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 4 | 0 | 1 | 0 | 1.00 | 0.80 | 0.00 |
| `humaneval_has_close_elements` | MCP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_sort_third` | ACP | 3 | 0 | 1 | 1 | 1.00 | 0.75 | 0.00 |
| `humaneval_sort_third` | MCP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_concert_hall` | ACP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_concert_hall` | MCP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_student_advisor` | ACP | 4 | 0 | 1 | 0 | 1.00 | 0.80 | 0.00 |
| `spider_student_advisor` | MCP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `toolbench_weather_pipeline` | ACP | 4 | 0 | 0 | 1 | 1.00 | 1.00 | 0.00 |
| `toolbench_weather_pipeline` | MCP | 4 | 1 | 0 | 0 | 0.80 | 1.00 | 0.20 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 0.80 | 18.6 | 2.6 | 2.6 | 8085 | 9.0 |
| `humaneval_has_close_elements` | MCP | 1.00 | 1.4 | 0.4 | — | 675 | 1.3 |
| `humaneval_sort_third` | ACP | 0.60 | 18.6 | 2.8 | 2.8 | 8549 | 9.3 |
| `humaneval_sort_third` | MCP | 1.00 | 1.4 | 0.4 | — | 822 | 2.2 |
| `spider_concert_hall` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 6545 | 8.7 |
| `spider_concert_hall` | MCP | 1.00 | 1.4 | 0.4 | — | 565 | 1.3 |
| `spider_student_advisor` | ACP | 0.80 | 17.0 | 2.2 | 2.2 | 5745 | 7.9 |
| `spider_student_advisor` | MCP | 1.00 | 1.4 | 0.4 | — | 482 | 1.1 |
| `toolbench_weather_pipeline` | ACP | 0.80 | 17.0 | 2.2 | 2.2 | 8358 | 10.9 |
| `toolbench_weather_pipeline` | MCP | 0.80 | 1.4 | 0.4 | — | 771 | 1.6 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `humaneval_has_close_elements` | 8085 | 675 | 0.1× |
| `humaneval_sort_third` | 8549 | 822 | 0.1× |
| `spider_concert_hall` | 6545 | 565 | 0.1× |
| `spider_student_advisor` | 5745 | 482 | 0.1× |
| `toolbench_weather_pipeline` | 8358 | 771 | 0.1× |
| **Mean** | **7456** | **663** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### humaneval_has_close_elements / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×2 | 21 | 3 | 11222 | 13.8 |
| 2 | PASS | ×1 | 17 | 2 | 6829 | 8.3 |
| 3 | PASS | — | 17 | 2 | 6813 | 7.4 |
| 4 | FAIL | ×4 | 21 | 4 | 8801 | 8.1 |
| 5 | PASS | — | 17 | 2 | 6759 | 7.2 |

### humaneval_has_close_elements / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 472 | 0.9 |
| 2 | PASS | ×1 | 2 | 1 | 1016 | 1.8 |
| 3 | PASS | — | 1 | 0 | 472 | 1.0 |
| 4 | PASS | ×2 | 2 | 1 | 944 | 1.9 |
| 5 | PASS | — | 1 | 0 | 472 | 1.1 |

### humaneval_sort_third / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | FAIL | ×3 | 21 | 4 | 10204 | 9.6 |
| 2 | PASS | ×1 | 17 | 2 | 7760 | 9.6 |
| 3 | PASS | — | 17 | 2 | 7674 | 8.7 |
| 4 | FAIL | ×4 | 21 | 4 | 9755 | 10.0 |
| 5 | PASS | — | 17 | 2 | 7350 | 8.5 |

### humaneval_sort_third / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 550 | 1.6 |
| 2 | PASS | ×1 | 2 | 1 | 1238 | 2.9 |
| 3 | PASS | — | 1 | 0 | 571 | 1.6 |
| 4 | PASS | ×2 | 2 | 1 | 1173 | 2.9 |
| 5 | PASS | — | 1 | 0 | 577 | 1.7 |

### spider_concert_hall / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×2 | 21 | 3 | 9274 | 11.6 |
| 2 | PASS | ×1 | 17 | 2 | 6301 | 8.1 |
| 3 | PASS | — | 17 | 2 | 6283 | 8.8 |
| 4 | PASS | ×2 | 13 | 1 | 4552 | 6.9 |
| 5 | PASS | — | 17 | 2 | 6313 | 8.1 |

### spider_concert_hall / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 399 | 0.9 |
| 2 | PASS | ×1 | 2 | 1 | 842 | 1.6 |
| 3 | PASS | — | 1 | 0 | 399 | 0.9 |
| 4 | PASS | ×2 | 2 | 1 | 787 | 2.0 |
| 5 | PASS | — | 1 | 0 | 399 | 1.1 |

### spider_student_advisor / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 13 | 1 | 4299 | 6.8 |
| 2 | PASS | ×2 | 21 | 3 | 7365 | 9.3 |
| 3 | PASS | — | 17 | 2 | 5671 | 7.2 |
| 4 | FAIL | ×4 | 21 | 4 | 7148 | 8.3 |
| 5 | PASS | — | 13 | 1 | 4240 | 7.8 |

### spider_student_advisor / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 341 | 0.9 |
| 2 | PASS | ×1 | 2 | 1 | 708 | 1.6 |
| 3 | PASS | — | 1 | 0 | 341 | 0.7 |
| 4 | PASS | ×2 | 2 | 1 | 679 | 1.7 |
| 5 | PASS | — | 1 | 0 | 341 | 0.8 |

### toolbench_weather_pipeline / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×2 | 21 | 3 | 11275 | 15.6 |
| 2 | PASS | ×1 | 17 | 2 | 7734 | 10.1 |
| 3 | PASS | — | 13 | 1 | 5803 | 8.4 |
| 4 | FAIL | ×4 | 21 | 4 | 11136 | 12.7 |
| 5 | PASS | — | 13 | 1 | 5841 | 7.9 |

### toolbench_weather_pipeline / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 547 | 1.0 |
| 2 | PASS | ×1 | 2 | 1 | 1138 | 1.9 |
| 3 | PASS | — | 1 | 0 | 547 | 1.4 |
| 4 | PASS | ×2 | 2 | 1 | 1078 | 2.1 |
| 5 | PASS | — | 1 | 0 | 547 | 1.7 |

## Failures

**humaneval_has_close_elements / ACP**
- trial 4: ABORTED [noise×4]

**humaneval_sort_third / ACP**
- trial 1: ABORTED [noise×3]
- trial 4: ABORTED [noise×4]

**spider_student_advisor / ACP**
- trial 4: ABORTED [noise×4]

**toolbench_weather_pipeline / ACP**
- trial 4: ABORTED [noise×4]

**toolbench_weather_pipeline / MCP**
- trial 4: ORACLE_FAIL [noise×2]

