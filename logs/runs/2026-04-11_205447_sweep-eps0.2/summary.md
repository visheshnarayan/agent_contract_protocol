# Benchmark Run: 2026-04-11_205447_sweep-eps0.2

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-11_205447_sweep-eps0.2` |
| Date / Time | 2026-04-11 20:54:47 |
| Label | sweep-eps0.2 |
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
| `humaneval_has_close_elements` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 6912 | 8.2 |
| `humaneval_has_close_elements` | MCP | 1.00 | 1.2 | 0.2 | — | 581 | 1.2 |
| `humaneval_sort_third` | ACP | 1.00 | 18.6 | 2.4 | 2.4 | 8859 | 9.4 |
| `humaneval_sort_third` | MCP | 1.00 | 1.2 | 0.2 | — | 701 | 1.9 |
| `spider_concert_hall` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 6286 | 8.4 |
| `spider_concert_hall` | MCP | 1.00 | 1.2 | 0.2 | — | 488 | 1.2 |
| `spider_student_advisor` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 5677 | 7.0 |
| `spider_student_advisor` | MCP | 1.00 | 1.2 | 0.2 | — | 414 | 1.1 |
| `toolbench_weather_pipeline` | ACP | 1.00 | 14.6 | 1.4 | 1.4 | 6499 | 9.0 |
| `toolbench_weather_pipeline` | MCP | 1.00 | 1.2 | 0.2 | — | 665 | 1.4 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `humaneval_has_close_elements` | 6912 | 581 | 0.1× |
| `humaneval_sort_third` | 8859 | 701 | 0.1× |
| `spider_concert_hall` | 6286 | 488 | 0.1× |
| `spider_student_advisor` | 5677 | 414 | 0.1× |
| `toolbench_weather_pipeline` | 6499 | 665 | 0.1× |
| **Mean** | **6847** | **570** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### humaneval_has_close_elements / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 6790 | 7.4 |
| 2 | PASS | ×1 | 17 | 2 | 7370 | 9.3 |
| 3 | PASS | — | 17 | 2 | 6819 | 8.1 |
| 4 | PASS | ×1 | 17 | 2 | 6786 | 7.5 |
| 5 | PASS | — | 17 | 2 | 6797 | 8.7 |

### humaneval_has_close_elements / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 472 | 1.1 |
| 2 | PASS | ×1 | 2 | 1 | 1016 | 1.9 |
| 3 | PASS | — | 1 | 0 | 472 | 1.0 |
| 4 | PASS | — | 1 | 0 | 472 | 1.1 |
| 5 | PASS | — | 1 | 0 | 472 | 0.9 |

### humaneval_sort_third / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 10652 | 10.0 |
| 2 | PASS | ×2 | 21 | 3 | 10841 | 9.8 |
| 3 | PASS | — | 17 | 2 | 7321 | 8.6 |
| 4 | PASS | ×1 | 17 | 2 | 7866 | 9.6 |
| 5 | PASS | — | 17 | 2 | 7615 | 9.1 |

### humaneval_sort_third / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 567 | 2.1 |
| 2 | PASS | ×1 | 2 | 1 | 1238 | 2.7 |
| 3 | PASS | — | 1 | 0 | 566 | 1.5 |
| 4 | PASS | — | 1 | 0 | 566 | 1.5 |
| 5 | PASS | — | 1 | 0 | 567 | 1.5 |

### spider_concert_hall / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 6421 | 8.6 |
| 2 | PASS | ×1 | 17 | 2 | 6320 | 8.8 |
| 3 | PASS | — | 17 | 2 | 6221 | 8.6 |
| 4 | PASS | ×1 | 17 | 2 | 6213 | 7.7 |
| 5 | PASS | — | 17 | 2 | 6254 | 8.4 |

### spider_concert_hall / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 399 | 1.2 |
| 2 | PASS | ×1 | 2 | 1 | 842 | 1.8 |
| 3 | PASS | — | 1 | 0 | 399 | 0.9 |
| 4 | PASS | — | 1 | 0 | 399 | 1.0 |
| 5 | PASS | — | 1 | 0 | 399 | 1.0 |

### spider_student_advisor / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 13 | 1 | 4297 | 6.4 |
| 2 | PASS | ×2 | 21 | 3 | 7288 | 7.4 |
| 3 | PASS | — | 17 | 2 | 5545 | 7.1 |
| 4 | PASS | ×1 | 17 | 2 | 5699 | 7.0 |
| 5 | PASS | — | 17 | 2 | 5555 | 7.3 |

### spider_student_advisor / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 341 | 0.7 |
| 2 | PASS | ×1 | 2 | 1 | 708 | 2.0 |
| 3 | PASS | — | 1 | 0 | 341 | 1.2 |
| 4 | PASS | — | 1 | 0 | 341 | 0.7 |
| 5 | PASS | — | 1 | 0 | 341 | 0.8 |

### toolbench_weather_pipeline / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 7603 | 9.7 |
| 2 | PASS | ×1 | 17 | 2 | 7717 | 10.2 |
| 3 | PASS | — | 13 | 1 | 5736 | 8.3 |
| 4 | PASS | — | 13 | 1 | 5673 | 8.5 |
| 5 | PASS | — | 13 | 1 | 5767 | 8.6 |

### toolbench_weather_pipeline / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 547 | 1.4 |
| 2 | PASS | ×1 | 2 | 1 | 1138 | 1.9 |
| 3 | PASS | — | 1 | 0 | 547 | 1.3 |
| 4 | PASS | — | 1 | 0 | 547 | 1.2 |
| 5 | PASS | — | 1 | 0 | 547 | 1.2 |

