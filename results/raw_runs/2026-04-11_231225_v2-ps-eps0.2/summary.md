# Benchmark Run: 2026-04-11_231225_v2-ps-eps0.2

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-11_231225_v2-ps-eps0.2` |
| Date / Time | 2026-04-11 23:12:25 |
| Label | v2-ps-eps0.2 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 10 |
| Noise rate (ε) | 0.2 |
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
| `humaneval_has_close_elements` | ACP | 10 | 5 | 5 | 1.00 | 1.00 |
| `humaneval_has_close_elements` | MCP | 10 | 2 | 8 | 1.00 | 1.00 |
| `humaneval_sort_third` | ACP | 10 | 5 | 5 | 1.00 | 1.00 |
| `humaneval_sort_third` | MCP | 10 | 1 | 9 | 1.00 | 1.00 |
| `spider_concert_hall` | ACP | 10 | 3 | 7 | 1.00 | 1.00 |
| `spider_concert_hall` | MCP | 10 | 1 | 9 | 1.00 | 1.00 |
| `spider_student_advisor` | ACP | 10 | 5 | 5 | 1.00 | 1.00 |
| `spider_student_advisor` | MCP | 10 | 3 | 7 | 1.00 | 1.00 |
| `toolbench_weather_pipeline` | ACP | 10 | 5 | 5 | 1.00 | 1.00 |
| `toolbench_weather_pipeline` | MCP | 10 | 3 | 7 | 1.00 | 1.00 |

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
| `humaneval_has_close_elements` | ACP | 1.00 | 17.4 | 2.1 | 2.1 | 7200 | 8.5 |
| `humaneval_has_close_elements` | MCP | 1.00 | 1.2 | 0.2 | — | 564 | 1.4 |
| `humaneval_sort_third` | ACP | 1.00 | 17.4 | 2.1 | 2.1 | 7925 | 9.0 |
| `humaneval_sort_third` | MCP | 1.00 | 1.1 | 0.1 | — | 626 | 1.8 |
| `spider_concert_hall` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 6298 | 8.3 |
| `spider_concert_hall` | MCP | 1.00 | 1.0 | 0.0 | — | 399 | 1.0 |
| `spider_student_advisor` | ACP | 1.00 | 17.4 | 2.1 | 2.1 | 5795 | 7.6 |
| `spider_student_advisor` | MCP | 1.00 | 1.3 | 0.3 | — | 450 | 1.0 |
| `toolbench_weather_pipeline` | ACP | 1.00 | 15.8 | 1.7 | 1.7 | 7045 | 9.4 |
| `toolbench_weather_pipeline` | MCP | 0.90 | 1.2 | 0.2 | — | 661 | 1.4 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `humaneval_has_close_elements` | 7200 | 564 | 0.1× |
| `humaneval_sort_third` | 7925 | 626 | 0.1× |
| `spider_concert_hall` | 6298 | 399 | 0.1× |
| `spider_student_advisor` | 5795 | 450 | 0.1× |
| `toolbench_weather_pipeline` | 7045 | 661 | 0.1× |
| **Mean** | **6853** | **540** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### humaneval_has_close_elements / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 6638 | 7.6 |
| 2 | PASS | ×1 | 17 | 2 | 6871 | 8.6 |
| 3 | PASS | — | 17 | 2 | 7534 | 9.0 |
| 4 | PASS | ×1 | 17 | 2 | 6800 | 7.9 |
| 5 | PASS | — | 17 | 2 | 6771 | 7.3 |
| 6 | PASS | — | 17 | 2 | 6805 | 8.0 |
| 7 | PASS | — | 17 | 2 | 6777 | 7.7 |
| 8 | PASS | ×1 | 17 | 2 | 6667 | 7.9 |
| 9 | PASS | ×1 | 21 | 3 | 10366 | 11.9 |
| 10 | PASS | — | 17 | 2 | 6773 | 9.3 |

### humaneval_has_close_elements / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 2 | 1 | 953 | 2.4 |
| 2 | PASS | — | 1 | 0 | 472 | 1.0 |
| 3 | PASS | — | 1 | 0 | 472 | 1.1 |
| 4 | PASS | — | 1 | 0 | 472 | 1.0 |
| 5 | PASS | — | 1 | 0 | 472 | 1.9 |
| 6 | PASS | — | 1 | 0 | 472 | 1.0 |
| 7 | PASS | — | 1 | 0 | 472 | 1.1 |
| 8 | PASS | ×1 | 2 | 1 | 916 | 2.0 |
| 9 | PASS | — | 1 | 0 | 472 | 1.6 |
| 10 | PASS | — | 1 | 0 | 472 | 1.0 |

### humaneval_sort_third / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 7478 | 9.0 |
| 2 | PASS | — | 17 | 2 | 7882 | 9.1 |
| 3 | PASS | ×1 | 21 | 3 | 10411 | 9.7 |
| 4 | PASS | — | 17 | 2 | 7806 | 9.2 |
| 5 | PASS | — | 17 | 2 | 7799 | 9.5 |
| 6 | PASS | ×1 | 17 | 2 | 7639 | 9.1 |
| 7 | PASS | — | 17 | 2 | 7914 | 9.1 |
| 8 | PASS | ×1 | 17 | 2 | 7341 | 8.4 |
| 9 | PASS | ×1 | 17 | 2 | 7192 | 8.5 |
| 10 | PASS | — | 17 | 2 | 7790 | 8.6 |

### humaneval_sort_third / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 569 | 1.4 |
| 2 | PASS | — | 1 | 0 | 567 | 1.5 |
| 3 | PASS | — | 1 | 0 | 566 | 1.9 |
| 4 | PASS | — | 1 | 0 | 566 | 2.2 |
| 5 | PASS | — | 1 | 0 | 566 | 1.5 |
| 6 | PASS | — | 1 | 0 | 566 | 1.5 |
| 7 | PASS | — | 1 | 0 | 566 | 1.6 |
| 8 | PASS | — | 1 | 0 | 562 | 1.4 |
| 9 | PASS | ×1 | 2 | 1 | 1162 | 3.1 |
| 10 | PASS | — | 1 | 0 | 566 | 1.5 |

### spider_concert_hall / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 6193 | 9.2 |
| 2 | PASS | — | 17 | 2 | 6357 | 8.4 |
| 3 | PASS | — | 17 | 2 | 6205 | 9.6 |
| 4 | PASS | — | 17 | 2 | 6391 | 7.7 |
| 5 | PASS | ×1 | 17 | 2 | 6291 | 7.9 |
| 6 | PASS | ×1 | 17 | 2 | 6279 | 8.5 |
| 7 | PASS | — | 17 | 2 | 6385 | 7.7 |
| 8 | PASS | — | 17 | 2 | 6255 | 8.0 |
| 9 | PASS | — | 17 | 2 | 6418 | 8.4 |
| 10 | PASS | — | 17 | 2 | 6208 | 7.7 |

### spider_concert_hall / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 399 | 0.9 |
| 2 | PASS | — | 1 | 0 | 399 | 1.1 |
| 3 | PASS | — | 1 | 0 | 399 | 0.8 |
| 4 | PASS | — | 1 | 0 | 399 | 1.1 |
| 5 | PASS | — | 1 | 0 | 399 | 1.0 |
| 6 | PASS | ×1 | 1 | 0 | 399 | 1.2 |
| 7 | PASS | — | 1 | 0 | 399 | 1.1 |
| 8 | PASS | — | 1 | 0 | 399 | 1.0 |
| 9 | PASS | — | 1 | 0 | 399 | 0.9 |
| 10 | PASS | — | 1 | 0 | 399 | 1.2 |

### spider_student_advisor / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 5600 | 8.2 |
| 2 | PASS | ×1 | 17 | 2 | 5652 | 7.0 |
| 3 | PASS | ×1 | 17 | 2 | 5548 | 7.0 |
| 4 | PASS | ×1 | 17 | 2 | 5487 | 7.5 |
| 5 | PASS | — | 17 | 2 | 5695 | 7.8 |
| 6 | PASS | — | 17 | 2 | 5558 | 7.7 |
| 7 | PASS | — | 17 | 2 | 5585 | 7.2 |
| 8 | PASS | — | 17 | 2 | 5783 | 8.1 |
| 9 | PASS | ×1 | 21 | 3 | 7406 | 8.0 |
| 10 | PASS | — | 17 | 2 | 5637 | 7.3 |

### spider_student_advisor / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 2 | 1 | 671 | 1.5 |
| 2 | PASS | ×1 | 2 | 1 | 774 | 1.9 |
| 3 | PASS | — | 1 | 0 | 341 | 0.7 |
| 4 | PASS | ×1 | 2 | 1 | 673 | 1.6 |
| 5 | PASS | — | 1 | 0 | 341 | 0.7 |
| 6 | PASS | — | 1 | 0 | 341 | 0.9 |
| 7 | PASS | — | 1 | 0 | 341 | 0.6 |
| 8 | PASS | — | 1 | 0 | 341 | 0.6 |
| 9 | PASS | — | 1 | 0 | 341 | 0.7 |
| 10 | PASS | — | 1 | 0 | 341 | 0.7 |

### toolbench_weather_pipeline / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 7637 | 10.7 |
| 2 | PASS | — | 13 | 1 | 5690 | 8.3 |
| 3 | PASS | ×1 | 17 | 2 | 7699 | 9.1 |
| 4 | PASS | — | 13 | 1 | 5751 | 8.6 |
| 5 | PASS | ×1 | 17 | 2 | 7582 | 9.4 |
| 6 | PASS | — | 17 | 2 | 7615 | 9.6 |
| 7 | PASS | ×1 | 17 | 2 | 7444 | 9.1 |
| 8 | PASS | — | 13 | 1 | 5863 | 10.0 |
| 9 | PASS | ×1 | 17 | 2 | 7640 | 9.3 |
| 10 | PASS | — | 17 | 2 | 7526 | 9.5 |

### toolbench_weather_pipeline / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 547 | 1.1 |
| 2 | PASS | — | 1 | 0 | 547 | 1.1 |
| 3 | PASS | ×1 | 1 | 0 | 547 | 1.0 |
| 4 | PASS | — | 1 | 0 | 547 | 1.2 |
| 5 | PASS | ×1 | 2 | 1 | 1138 | 1.9 |
| 6 | PASS | — | 1 | 0 | 545 | 2.2 |
| 7 | PASS | ×1 | 2 | 1 | 1097 | 1.9 |
| 8 | PASS | — | 1 | 0 | 547 | 1.0 |
| 9 | PASS | — | 1 | 0 | 547 | 1.2 |
| 10 | PASS | — | 1 | 0 | 547 | 1.4 |

## Failures

**toolbench_weather_pipeline / MCP**
- trial 3: ORACLE_FAIL [noise×1]

