# Benchmark Run: 2026-04-11_225907_v2-ps-eps0

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-11_225907_v2-ps-eps0` |
| Date / Time | 2026-04-11 22:59:07 |
| Label | v2-ps-eps0 |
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
| `humaneval_has_close_elements` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 6872 | 7.8 |
| `humaneval_has_close_elements` | MCP | 1.00 | 1.0 | 0.0 | — | 472 | 1.0 |
| `humaneval_sort_third` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 7519 | 9.0 |
| `humaneval_sort_third` | MCP | 1.00 | 1.0 | 0.0 | — | 567 | 1.5 |
| `spider_concert_hall` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 6260 | 8.8 |
| `spider_concert_hall` | MCP | 1.00 | 1.0 | 0.0 | — | 399 | 1.1 |
| `spider_student_advisor` | ACP | 1.00 | 16.2 | 1.8 | 1.8 | 5353 | 7.5 |
| `spider_student_advisor` | MCP | 1.00 | 1.0 | 0.0 | — | 341 | 0.8 |
| `toolbench_weather_pipeline` | ACP | 1.00 | 13.8 | 1.2 | 1.2 | 6153 | 8.6 |
| `toolbench_weather_pipeline` | MCP | 1.00 | 1.0 | 0.0 | — | 547 | 1.3 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `humaneval_has_close_elements` | 6872 | 472 | 0.1× |
| `humaneval_sort_third` | 7519 | 567 | 0.1× |
| `spider_concert_hall` | 6260 | 399 | 0.1× |
| `spider_student_advisor` | 5353 | 341 | 0.1× |
| `toolbench_weather_pipeline` | 6153 | 547 | 0.1× |
| **Mean** | **6431** | **465** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### humaneval_has_close_elements / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 6803 | 7.8 |
| 2 | PASS | — | 17 | 2 | 6783 | 8.0 |
| 3 | PASS | — | 17 | 2 | 6815 | 8.1 |
| 4 | PASS | — | 17 | 2 | 6751 | 7.3 |
| 5 | PASS | — | 17 | 2 | 7207 | 7.7 |

### humaneval_has_close_elements / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 472 | 0.9 |
| 2 | PASS | — | 1 | 0 | 472 | 0.9 |
| 3 | PASS | — | 1 | 0 | 472 | 1.1 |
| 4 | PASS | — | 1 | 0 | 472 | 1.0 |
| 5 | PASS | — | 1 | 0 | 472 | 1.1 |

### humaneval_sort_third / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 7177 | 7.7 |
| 2 | PASS | — | 17 | 2 | 7288 | 10.2 |
| 3 | PASS | — | 17 | 2 | 7418 | 8.5 |
| 4 | PASS | — | 17 | 2 | 7847 | 9.1 |
| 5 | PASS | — | 17 | 2 | 7867 | 9.4 |

### humaneval_sort_third / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 566 | 1.5 |
| 2 | PASS | — | 1 | 0 | 567 | 1.4 |
| 3 | PASS | — | 1 | 0 | 567 | 1.4 |
| 4 | PASS | — | 1 | 0 | 566 | 1.4 |
| 5 | PASS | — | 1 | 0 | 569 | 1.6 |

### spider_concert_hall / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 6244 | 10.6 |
| 2 | PASS | — | 17 | 2 | 6234 | 8.0 |
| 3 | PASS | — | 17 | 2 | 6277 | 8.6 |
| 4 | PASS | — | 17 | 2 | 6319 | 8.2 |
| 5 | PASS | — | 17 | 2 | 6226 | 8.4 |

### spider_concert_hall / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 399 | 1.5 |
| 2 | PASS | — | 1 | 0 | 399 | 0.9 |
| 3 | PASS | — | 1 | 0 | 399 | 1.1 |
| 4 | PASS | — | 1 | 0 | 399 | 0.9 |
| 5 | PASS | — | 1 | 0 | 399 | 1.0 |

### spider_student_advisor / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 5677 | 7.3 |
| 2 | PASS | — | 17 | 2 | 5517 | 7.7 |
| 3 | PASS | — | 17 | 2 | 5589 | 7.7 |
| 4 | PASS | — | 17 | 2 | 5803 | 9.0 |
| 5 | PASS | — | 13 | 1 | 4180 | 5.7 |

### spider_student_advisor / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 341 | 0.8 |
| 2 | PASS | — | 1 | 0 | 341 | 0.7 |
| 3 | PASS | — | 1 | 0 | 341 | 0.7 |
| 4 | PASS | — | 1 | 0 | 341 | 0.8 |
| 5 | PASS | — | 1 | 0 | 341 | 1.0 |

### toolbench_weather_pipeline / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 13 | 1 | 5788 | 8.2 |
| 2 | PASS | — | 13 | 1 | 5784 | 8.8 |
| 3 | PASS | — | 13 | 1 | 5877 | 8.2 |
| 4 | PASS | — | 17 | 2 | 7510 | 9.4 |
| 5 | PASS | — | 13 | 1 | 5804 | 8.3 |

### toolbench_weather_pipeline / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 547 | 1.2 |
| 2 | PASS | — | 1 | 0 | 547 | 1.2 |
| 3 | PASS | — | 1 | 0 | 547 | 1.6 |
| 4 | PASS | — | 1 | 0 | 547 | 1.3 |
| 5 | PASS | — | 1 | 0 | 547 | 1.2 |

