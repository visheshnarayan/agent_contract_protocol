# Benchmark Run: 2026-04-11_213550_per-session-eps0.5

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-11_213550_per-session-eps0.5` |
| Date / Time | 2026-04-11 21:35:50 |
| Label | per-session-eps0.5 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 5 |
| Noise rate (ε) | 0.5 |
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
| `humaneval_has_close_elements` | 0.60 | 1.00 | -0.40 | **MCP** |
| `humaneval_sort_third` | 0.60 | 1.00 | -0.40 | **MCP** |
| `spider_concert_hall` | 0.60 | 1.00 | -0.40 | **MCP** |
| `spider_student_advisor` | 0.60 | 1.00 | -0.40 | **MCP** |
| `toolbench_weather_pipeline` | 0.80 | 0.80 | +0.00 | Tied |
| **Mean** | **0.64** | **0.96** | **-0.32** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 5 | 5 | 0 | 0.60 | — |
| `humaneval_has_close_elements` | MCP | 5 | 3 | 2 | 1.00 | 1.00 |
| `humaneval_sort_third` | ACP | 5 | 5 | 0 | 0.60 | — |
| `humaneval_sort_third` | MCP | 5 | 3 | 2 | 1.00 | 1.00 |
| `spider_concert_hall` | ACP | 5 | 5 | 0 | 0.60 | — |
| `spider_concert_hall` | MCP | 5 | 3 | 2 | 1.00 | 1.00 |
| `spider_student_advisor` | ACP | 5 | 5 | 0 | 0.60 | — |
| `spider_student_advisor` | MCP | 5 | 3 | 2 | 1.00 | 1.00 |
| `toolbench_weather_pipeline` | ACP | 5 | 5 | 0 | 0.80 | — |
| `toolbench_weather_pipeline` | MCP | 5 | 3 | 2 | 1.00 | 1.00 |

## Confusion Matrix

**TP** = committed + oracle passed  **FP** = committed + oracle failed (wrong answer committed — critical MCP risk)  **FN** = aborted + oracle would pass last output (Strictness Tax)  **TN** = aborted + oracle also fails (correct abort)

| Scenario | Protocol | TP | FP | FN | TN | Precision | Recall | FP Rate |
|---|---|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 3 | 0 | 1 | 1 | 1.00 | 0.75 | 0.00 |
| `humaneval_has_close_elements` | MCP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_sort_third` | ACP | 3 | 0 | 1 | 1 | 1.00 | 0.75 | 0.00 |
| `humaneval_sort_third` | MCP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_concert_hall` | ACP | 3 | 0 | 1 | 1 | 1.00 | 0.75 | 0.00 |
| `spider_concert_hall` | MCP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_student_advisor` | ACP | 3 | 0 | 1 | 1 | 1.00 | 0.75 | 0.00 |
| `spider_student_advisor` | MCP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `toolbench_weather_pipeline` | ACP | 4 | 0 | 0 | 1 | 1.00 | 1.00 | 0.00 |
| `toolbench_weather_pipeline` | MCP | 4 | 1 | 0 | 0 | 0.80 | 1.00 | 0.20 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 0.60 | 19.4 | 3.0 | 3.0 | 8608 | 9.7 |
| `humaneval_has_close_elements` | MCP | 1.00 | 1.6 | 0.6 | — | 774 | 1.8 |
| `humaneval_sort_third` | ACP | 0.60 | 20.2 | 3.2 | 3.2 | 10131 | 11.0 |
| `humaneval_sort_third` | MCP | 1.00 | 1.6 | 0.6 | — | 947 | 2.4 |
| `spider_concert_hall` | ACP | 0.60 | 19.4 | 3.0 | 3.0 | 7817 | 10.7 |
| `spider_concert_hall` | MCP | 1.00 | 1.6 | 0.6 | — | 644 | 1.7 |
| `spider_student_advisor` | ACP | 0.60 | 19.4 | 3.0 | 3.0 | 7065 | 9.2 |
| `spider_student_advisor` | MCP | 1.00 | 1.6 | 0.6 | — | 551 | 1.2 |
| `toolbench_weather_pipeline` | ACP | 0.80 | 17.0 | 2.2 | 2.2 | 8381 | 11.6 |
| `toolbench_weather_pipeline` | MCP | 0.80 | 1.6 | 0.6 | — | 882 | 1.8 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `humaneval_has_close_elements` | 8608 | 774 | 0.1× |
| `humaneval_sort_third` | 10131 | 947 | 0.1× |
| `spider_concert_hall` | 7817 | 644 | 0.1× |
| `spider_student_advisor` | 7065 | 551 | 0.1× |
| `toolbench_weather_pipeline` | 8381 | 882 | 0.1× |
| **Mean** | **8400** | **760** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### humaneval_has_close_elements / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×2 | 21 | 3 | 10315 | 12.3 |
| 2 | PASS | ×2 | 17 | 2 | 6826 | 8.0 |
| 3 | FAIL | ×3 | 21 | 4 | 9703 | 10.6 |
| 4 | FAIL | ×4 | 21 | 4 | 8845 | 8.8 |
| 5 | PASS | ×1 | 17 | 2 | 7352 | 9.0 |

### humaneval_has_close_elements / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 472 | 1.1 |
| 2 | PASS | ×2 | 3 | 2 | 1510 | 3.3 |
| 3 | PASS | ×1 | 1 | 0 | 472 | 1.2 |
| 4 | PASS | ×2 | 2 | 1 | 944 | 2.0 |
| 5 | PASS | — | 1 | 0 | 472 | 1.3 |

### humaneval_sort_third / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×2 | 21 | 3 | 11422 | 13.7 |
| 2 | PASS | ×2 | 21 | 3 | 10066 | 8.7 |
| 3 | FAIL | ×3 | 21 | 4 | 9868 | 9.5 |
| 4 | FAIL | ×4 | 21 | 4 | 11632 | 14.1 |
| 5 | PASS | ×1 | 17 | 2 | 7665 | 8.8 |

### humaneval_sort_third / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 566 | 1.5 |
| 2 | PASS | ×2 | 3 | 2 | 1877 | 4.2 |
| 3 | PASS | ×1 | 1 | 0 | 569 | 1.4 |
| 4 | PASS | ×2 | 2 | 1 | 1158 | 3.0 |
| 5 | PASS | — | 1 | 0 | 566 | 1.7 |

### spider_concert_hall / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×2 | 21 | 3 | 9364 | 13.9 |
| 2 | PASS | ×2 | 17 | 2 | 6267 | 8.7 |
| 3 | FAIL | ×3 | 21 | 4 | 8061 | 9.2 |
| 4 | FAIL | ×4 | 21 | 4 | 9173 | 12.5 |
| 5 | PASS | ×1 | 17 | 2 | 6220 | 9.3 |

### spider_concert_hall / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 399 | 1.1 |
| 2 | PASS | ×2 | 3 | 2 | 1238 | 2.6 |
| 3 | PASS | ×1 | 1 | 0 | 399 | 1.1 |
| 4 | PASS | ×2 | 2 | 1 | 787 | 2.6 |
| 5 | PASS | — | 1 | 0 | 399 | 1.0 |

### spider_student_advisor / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×2 | 21 | 3 | 8285 | 11.0 |
| 2 | PASS | ×2 | 17 | 2 | 5700 | 8.9 |
| 3 | FAIL | ×3 | 21 | 4 | 7289 | 8.0 |
| 4 | FAIL | ×4 | 21 | 4 | 8384 | 11.0 |
| 5 | PASS | ×1 | 17 | 2 | 5668 | 6.9 |

### spider_student_advisor / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 341 | 1.0 |
| 2 | PASS | ×2 | 3 | 2 | 1052 | 2.0 |
| 3 | PASS | ×1 | 1 | 0 | 341 | 0.9 |
| 4 | PASS | ×2 | 2 | 1 | 679 | 1.5 |
| 5 | PASS | — | 1 | 0 | 341 | 0.8 |

### toolbench_weather_pipeline / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×2 | 21 | 3 | 11515 | 13.9 |
| 2 | PASS | ×2 | 17 | 2 | 7676 | 10.0 |
| 3 | PASS | ×1 | 13 | 1 | 5828 | 10.9 |
| 4 | FAIL | ×4 | 21 | 4 | 11142 | 14.3 |
| 5 | PASS | ×1 | 13 | 1 | 5742 | 8.8 |

### toolbench_weather_pipeline / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 547 | 1.1 |
| 2 | PASS | ×2 | 3 | 2 | 1687 | 3.3 |
| 3 | PASS | ×1 | 1 | 0 | 551 | 1.2 |
| 4 | PASS | ×2 | 2 | 1 | 1078 | 2.3 |
| 5 | PASS | — | 1 | 0 | 547 | 1.3 |

## Failures

**humaneval_has_close_elements / ACP**
- trial 3: ABORTED [noise×3]
- trial 4: ABORTED [noise×4]

**humaneval_sort_third / ACP**
- trial 3: ABORTED [noise×3]
- trial 4: ABORTED [noise×4]

**spider_concert_hall / ACP**
- trial 3: ABORTED [noise×3]
- trial 4: ABORTED [noise×4]

**spider_student_advisor / ACP**
- trial 3: ABORTED [noise×3]
- trial 4: ABORTED [noise×4]

**toolbench_weather_pipeline / ACP**
- trial 4: ABORTED [noise×4]

**toolbench_weather_pipeline / MCP**
- trial 4: ORACLE_FAIL [noise×2]

