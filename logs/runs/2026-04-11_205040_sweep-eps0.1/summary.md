# Benchmark Run: 2026-04-11_205040_sweep-eps0.1

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-11_205040_sweep-eps0.1` |
| Date / Time | 2026-04-11 20:50:40 |
| Label | sweep-eps0.1 |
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
| `humaneval_has_close_elements` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 6921 | 8.5 |
| `humaneval_has_close_elements` | MCP | 1.00 | 1.2 | 0.2 | — | 581 | 1.3 |
| `humaneval_sort_third` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 7679 | 8.5 |
| `humaneval_sort_third` | MCP | 1.00 | 1.2 | 0.2 | — | 702 | 1.9 |
| `spider_concert_hall` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 6259 | 8.0 |
| `spider_concert_hall` | MCP | 1.00 | 1.2 | 0.2 | — | 488 | 1.1 |
| `spider_student_advisor` | ACP | 1.00 | 17.8 | 2.2 | 2.2 | 5998 | 8.1 |
| `spider_student_advisor` | MCP | 1.00 | 1.2 | 0.2 | — | 414 | 1.0 |
| `toolbench_weather_pipeline` | ACP | 1.00 | 14.6 | 1.4 | 1.4 | 6499 | 9.4 |
| `toolbench_weather_pipeline` | MCP | 1.00 | 1.2 | 0.2 | — | 665 | 1.3 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `humaneval_has_close_elements` | 6921 | 581 | 0.1× |
| `humaneval_sort_third` | 7679 | 702 | 0.1× |
| `spider_concert_hall` | 6259 | 488 | 0.1× |
| `spider_student_advisor` | 5998 | 414 | 0.1× |
| `toolbench_weather_pipeline` | 6499 | 665 | 0.1× |
| **Mean** | **6671** | **570** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### humaneval_has_close_elements / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 6818 | 8.3 |
| 2 | PASS | ×1 | 17 | 2 | 7342 | 8.5 |
| 3 | PASS | — | 17 | 2 | 6815 | 8.6 |
| 4 | PASS | ×1 | 17 | 2 | 6831 | 8.8 |
| 5 | PASS | — | 17 | 2 | 6798 | 8.5 |

### humaneval_has_close_elements / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 472 | 0.9 |
| 2 | PASS | ×1 | 2 | 1 | 1016 | 1.9 |
| 3 | PASS | — | 1 | 0 | 472 | 1.8 |
| 4 | PASS | — | 1 | 0 | 472 | 1.0 |
| 5 | PASS | — | 1 | 0 | 472 | 0.9 |

### humaneval_sort_third / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 7600 | 8.3 |
| 2 | PASS | ×1 | 17 | 2 | 7763 | 8.7 |
| 3 | PASS | — | 17 | 2 | 7896 | 8.8 |
| 4 | PASS | ×1 | 17 | 2 | 7354 | 8.0 |
| 5 | PASS | — | 17 | 2 | 7783 | 8.8 |

### humaneval_sort_third / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 566 | 1.6 |
| 2 | PASS | ×1 | 2 | 1 | 1244 | 2.7 |
| 3 | PASS | — | 1 | 0 | 566 | 1.7 |
| 4 | PASS | — | 1 | 0 | 566 | 1.6 |
| 5 | PASS | — | 1 | 0 | 566 | 1.8 |

### spider_concert_hall / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 6223 | 8.8 |
| 2 | PASS | ×1 | 17 | 2 | 6271 | 8.2 |
| 3 | PASS | — | 17 | 2 | 6268 | 7.6 |
| 4 | PASS | ×1 | 17 | 2 | 6241 | 7.7 |
| 5 | PASS | — | 17 | 2 | 6293 | 7.7 |

### spider_concert_hall / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 399 | 1.0 |
| 2 | PASS | ×1 | 2 | 1 | 842 | 1.9 |
| 3 | PASS | — | 1 | 0 | 399 | 0.9 |
| 4 | PASS | — | 1 | 0 | 399 | 0.8 |
| 5 | PASS | — | 1 | 0 | 399 | 1.1 |

### spider_student_advisor / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 5575 | 7.2 |
| 2 | PASS | ×2 | 21 | 3 | 7363 | 10.7 |
| 3 | PASS | — | 17 | 2 | 5742 | 7.7 |
| 4 | PASS | ×1 | 17 | 2 | 5746 | 8.0 |
| 5 | PASS | — | 17 | 2 | 5566 | 6.8 |

### spider_student_advisor / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 341 | 1.0 |
| 2 | PASS | ×1 | 2 | 1 | 708 | 1.6 |
| 3 | PASS | — | 1 | 0 | 341 | 0.7 |
| 4 | PASS | — | 1 | 0 | 341 | 0.8 |
| 5 | PASS | — | 1 | 0 | 341 | 0.7 |

### toolbench_weather_pipeline / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 7478 | 8.9 |
| 2 | PASS | ×1 | 17 | 2 | 7547 | 11.2 |
| 3 | PASS | — | 13 | 1 | 5796 | 9.1 |
| 4 | PASS | — | 13 | 1 | 5875 | 8.3 |
| 5 | PASS | — | 13 | 1 | 5800 | 9.3 |

### toolbench_weather_pipeline / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 547 | 1.1 |
| 2 | PASS | ×1 | 2 | 1 | 1138 | 1.9 |
| 3 | PASS | — | 1 | 0 | 547 | 1.1 |
| 4 | PASS | — | 1 | 0 | 547 | 1.0 |
| 5 | PASS | — | 1 | 0 | 547 | 1.2 |

