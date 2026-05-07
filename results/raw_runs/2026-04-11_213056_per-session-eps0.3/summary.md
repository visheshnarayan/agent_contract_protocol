# Benchmark Run: 2026-04-11_213056_per-session-eps0.3

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-11_213056_per-session-eps0.3` |
| Date / Time | 2026-04-11 21:30:56 |
| Label | per-session-eps0.3 |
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
| Noise model | per_call |
| Scenarios | `humaneval_has_close_elements`, `humaneval_sort_third`, `spider_concert_hall`, `spider_student_advisor`, `toolbench_weather_pipeline` |

## Task Completion Rate (TCR) — Overall

| Scenario | ACP TCR | MCP TCR | Δ (ACP − MCP) | Winner |
|---|---|---|---|---|
| `humaneval_has_close_elements` | 0.80 | 1.00 | -0.20 | **MCP** |
| `humaneval_sort_third` | 0.80 | 1.00 | -0.20 | **MCP** |
| `spider_concert_hall` | 0.80 | 1.00 | -0.20 | **MCP** |
| `spider_student_advisor` | 0.80 | 1.00 | -0.20 | **MCP** |
| `toolbench_weather_pipeline` | 0.80 | 0.80 | +0.00 | Tied |
| **Mean** | **0.80** | **0.96** | **-0.16** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 5 | 3 | 2 | 0.67 | 1.00 |
| `humaneval_has_close_elements` | MCP | 5 | 2 | 3 | 1.00 | 1.00 |
| `humaneval_sort_third` | ACP | 5 | 3 | 2 | 0.67 | 1.00 |
| `humaneval_sort_third` | MCP | 5 | 2 | 3 | 1.00 | 1.00 |
| `spider_concert_hall` | ACP | 5 | 3 | 2 | 0.67 | 1.00 |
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
| `humaneval_sort_third` | ACP | 4 | 0 | 1 | 0 | 1.00 | 0.80 | 0.00 |
| `humaneval_sort_third` | MCP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_concert_hall` | ACP | 4 | 0 | 1 | 0 | 1.00 | 0.80 | 0.00 |
| `spider_concert_hall` | MCP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_student_advisor` | ACP | 4 | 0 | 1 | 0 | 1.00 | 0.80 | 0.00 |
| `spider_student_advisor` | MCP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `toolbench_weather_pipeline` | ACP | 4 | 0 | 0 | 1 | 1.00 | 1.00 | 0.00 |
| `toolbench_weather_pipeline` | MCP | 4 | 1 | 0 | 0 | 0.80 | 1.00 | 0.20 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 0.80 | 18.6 | 2.6 | 2.6 | 8033 | 8.9 |
| `humaneval_has_close_elements` | MCP | 1.00 | 1.4 | 0.4 | — | 675 | 1.4 |
| `humaneval_sort_third` | ACP | 0.80 | 19.4 | 2.8 | 2.8 | 9562 | 10.8 |
| `humaneval_sort_third` | MCP | 1.00 | 1.4 | 0.4 | — | 819 | 2.3 |
| `spider_concert_hall` | ACP | 0.80 | 18.6 | 2.6 | 2.6 | 7493 | 10.5 |
| `spider_concert_hall` | MCP | 1.00 | 1.4 | 0.4 | — | 565 | 1.4 |
| `spider_student_advisor` | ACP | 0.80 | 18.6 | 2.6 | 2.6 | 6764 | 9.4 |
| `spider_student_advisor` | MCP | 1.00 | 1.4 | 0.4 | — | 482 | 1.4 |
| `toolbench_weather_pipeline` | ACP | 0.80 | 17.8 | 2.4 | 2.4 | 8607 | 10.5 |
| `toolbench_weather_pipeline` | MCP | 0.80 | 1.4 | 0.4 | — | 771 | 1.6 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `humaneval_has_close_elements` | 8033 | 675 | 0.1× |
| `humaneval_sort_third` | 9562 | 819 | 0.1× |
| `spider_concert_hall` | 7493 | 565 | 0.1× |
| `spider_student_advisor` | 6764 | 482 | 0.1× |
| `toolbench_weather_pipeline` | 8607 | 771 | 0.1× |
| **Mean** | **8092** | **662** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### humaneval_has_close_elements / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×2 | 21 | 3 | 10384 | 12.6 |
| 2 | PASS | ×1 | 17 | 2 | 6780 | 7.4 |
| 3 | PASS | — | 17 | 2 | 6784 | 7.9 |
| 4 | FAIL | ×4 | 21 | 4 | 8781 | 7.7 |
| 5 | PASS | — | 17 | 2 | 7434 | 9.1 |

### humaneval_has_close_elements / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 472 | 1.0 |
| 2 | PASS | ×1 | 2 | 1 | 1016 | 2.0 |
| 3 | PASS | — | 1 | 0 | 472 | 1.1 |
| 4 | PASS | ×2 | 2 | 1 | 944 | 1.9 |
| 5 | PASS | — | 1 | 0 | 472 | 1.2 |

### humaneval_sort_third / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×2 | 21 | 3 | 11973 | 13.3 |
| 2 | PASS | ×2 | 21 | 3 | 11001 | 10.5 |
| 3 | PASS | — | 17 | 2 | 7433 | 8.1 |
| 4 | FAIL | ×4 | 21 | 4 | 9851 | 12.9 |
| 5 | PASS | — | 17 | 2 | 7550 | 9.1 |

### humaneval_sort_third / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 569 | 1.7 |
| 2 | PASS | ×1 | 2 | 1 | 1244 | 3.2 |
| 3 | PASS | — | 1 | 0 | 566 | 2.4 |
| 4 | PASS | ×2 | 2 | 1 | 1166 | 2.8 |
| 5 | PASS | — | 1 | 0 | 548 | 1.4 |

### spider_concert_hall / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×2 | 21 | 3 | 9509 | 15.5 |
| 2 | PASS | ×1 | 17 | 2 | 6225 | 7.4 |
| 3 | PASS | — | 17 | 2 | 6314 | 8.9 |
| 4 | FAIL | ×4 | 21 | 4 | 9178 | 13.0 |
| 5 | PASS | — | 17 | 2 | 6237 | 7.8 |

### spider_concert_hall / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 399 | 0.9 |
| 2 | PASS | ×1 | 2 | 1 | 842 | 2.2 |
| 3 | PASS | — | 1 | 0 | 399 | 0.9 |
| 4 | PASS | ×2 | 2 | 1 | 787 | 2.1 |
| 5 | PASS | — | 1 | 0 | 399 | 1.1 |

### spider_student_advisor / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×2 | 21 | 3 | 8507 | 12.0 |
| 2 | PASS | ×1 | 17 | 2 | 5749 | 9.1 |
| 3 | PASS | — | 17 | 2 | 5697 | 7.7 |
| 4 | FAIL | ×4 | 21 | 4 | 8228 | 10.8 |
| 5 | PASS | — | 17 | 2 | 5639 | 7.4 |

### spider_student_advisor / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 341 | 0.9 |
| 2 | PASS | ×1 | 2 | 1 | 708 | 2.9 |
| 3 | PASS | — | 1 | 0 | 341 | 0.8 |
| 4 | PASS | ×2 | 2 | 1 | 679 | 1.8 |
| 5 | PASS | — | 1 | 0 | 341 | 0.8 |

### toolbench_weather_pipeline / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×2 | 21 | 3 | 11044 | 13.0 |
| 2 | PASS | ×1 | 17 | 2 | 7583 | 10.0 |
| 3 | PASS | — | 13 | 1 | 5742 | 8.6 |
| 4 | FAIL | ×4 | 21 | 4 | 11056 | 12.1 |
| 5 | PASS | — | 17 | 2 | 7612 | 8.7 |

### toolbench_weather_pipeline / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 547 | 1.0 |
| 2 | PASS | ×1 | 2 | 1 | 1138 | 1.8 |
| 3 | PASS | — | 1 | 0 | 547 | 1.0 |
| 4 | PASS | ×2 | 2 | 1 | 1078 | 2.8 |
| 5 | PASS | — | 1 | 0 | 547 | 1.2 |

## Failures

**humaneval_has_close_elements / ACP**
- trial 4: ABORTED [noise×4]

**humaneval_sort_third / ACP**
- trial 4: ABORTED [noise×4]

**spider_concert_hall / ACP**
- trial 4: ABORTED [noise×4]

**spider_student_advisor / ACP**
- trial 4: ABORTED [noise×4]

**toolbench_weather_pipeline / ACP**
- trial 4: ABORTED [noise×4]

**toolbench_weather_pipeline / MCP**
- trial 4: ORACLE_FAIL [noise×2]

