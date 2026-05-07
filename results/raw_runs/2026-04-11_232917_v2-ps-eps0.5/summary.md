# Benchmark Run: 2026-04-11_232917_v2-ps-eps0.5

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-11_232917_v2-ps-eps0.5` |
| Date / Time | 2026-04-11 23:29:17 |
| Label | v2-ps-eps0.5 |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 10 |
| Noise rate (ε) | 0.5 |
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
| `humaneval_has_close_elements` | ACP | 10 | 8 | 2 | 1.00 | 1.00 |
| `humaneval_has_close_elements` | MCP | 10 | 5 | 5 | 1.00 | 1.00 |
| `humaneval_sort_third` | ACP | 10 | 10 | 0 | 1.00 | — |
| `humaneval_sort_third` | MCP | 10 | 4 | 6 | 1.00 | 1.00 |
| `spider_concert_hall` | ACP | 10 | 7 | 3 | 1.00 | 1.00 |
| `spider_concert_hall` | MCP | 10 | 3 | 7 | 1.00 | 1.00 |
| `spider_student_advisor` | ACP | 10 | 10 | 0 | 1.00 | — |
| `spider_student_advisor` | MCP | 10 | 6 | 4 | 1.00 | 1.00 |
| `toolbench_weather_pipeline` | ACP | 10 | 8 | 2 | 1.00 | 1.00 |
| `toolbench_weather_pipeline` | MCP | 10 | 6 | 4 | 1.00 | 1.00 |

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
| `humaneval_has_close_elements` | ACP | 1.00 | 17.4 | 2.1 | 2.1 | 7174 | 8.4 |
| `humaneval_has_close_elements` | MCP | 1.00 | 1.4 | 0.4 | — | 676 | 1.4 |
| `humaneval_sort_third` | ACP | 1.00 | 18.2 | 2.3 | 2.3 | 8313 | 9.1 |
| `humaneval_sort_third` | MCP | 1.00 | 1.1 | 0.1 | — | 625 | 1.6 |
| `spider_concert_hall` | ACP | 1.00 | 17.4 | 2.1 | 2.1 | 6538 | 8.4 |
| `spider_concert_hall` | MCP | 1.00 | 1.0 | 0.0 | — | 399 | 1.1 |
| `spider_student_advisor` | ACP | 1.00 | 18.2 | 2.3 | 2.3 | 6160 | 8.1 |
| `spider_student_advisor` | MCP | 1.00 | 1.0 | 0.0 | — | 341 | 0.9 |
| `toolbench_weather_pipeline` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 7697 | 9.9 |
| `toolbench_weather_pipeline` | MCP | 0.90 | 1.4 | 0.4 | — | 764 | 1.6 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `humaneval_has_close_elements` | 7174 | 676 | 0.1× |
| `humaneval_sort_third` | 8313 | 625 | 0.1× |
| `spider_concert_hall` | 6538 | 399 | 0.1× |
| `spider_student_advisor` | 6160 | 341 | 0.1× |
| `toolbench_weather_pipeline` | 7697 | 764 | 0.1× |
| **Mean** | **7177** | **561** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### humaneval_has_close_elements / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 6872 | 8.1 |
| 2 | PASS | ×1 | 21 | 3 | 8879 | 8.8 |
| 3 | PASS | ×1 | 17 | 2 | 7348 | 9.5 |
| 4 | PASS | ×1 | 17 | 2 | 6760 | 8.6 |
| 5 | PASS | ×1 | 17 | 2 | 6644 | 8.2 |
| 6 | PASS | — | 17 | 2 | 6814 | 8.1 |
| 7 | PASS | ×1 | 17 | 2 | 7510 | 9.1 |
| 8 | PASS | ×1 | 17 | 2 | 6830 | 8.1 |
| 9 | PASS | ×1 | 17 | 2 | 7330 | 8.3 |
| 10 | PASS | — | 17 | 2 | 6756 | 7.7 |

### humaneval_has_close_elements / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 2 | 1 | 1013 | 1.9 |
| 2 | PASS | ×1 | 2 | 1 | 966 | 2.0 |
| 3 | PASS | — | 1 | 0 | 472 | 1.1 |
| 4 | PASS | ×1 | 1 | 0 | 472 | 1.0 |
| 5 | PASS | ×1 | 2 | 1 | 940 | 1.9 |
| 6 | PASS | — | 1 | 0 | 472 | 0.9 |
| 7 | PASS | — | 1 | 0 | 472 | 1.2 |
| 8 | PASS | — | 1 | 0 | 472 | 1.1 |
| 9 | PASS | ×1 | 2 | 1 | 1013 | 2.2 |
| 10 | PASS | — | 1 | 0 | 472 | 0.9 |

### humaneval_sort_third / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 10404 | 9.4 |
| 2 | PASS | ×1 | 21 | 3 | 9860 | 9.6 |
| 3 | PASS | ×1 | 17 | 2 | 7351 | 8.1 |
| 4 | PASS | ×1 | 17 | 2 | 7590 | 8.6 |
| 5 | PASS | ×1 | 17 | 2 | 7369 | 8.1 |
| 6 | PASS | ×1 | 17 | 2 | 7971 | 9.7 |
| 7 | PASS | ×1 | 21 | 3 | 10375 | 9.9 |
| 8 | PASS | ×1 | 17 | 2 | 7580 | 9.8 |
| 9 | PASS | ×1 | 17 | 2 | 7330 | 8.6 |
| 10 | PASS | ×1 | 17 | 2 | 7300 | 9.6 |

### humaneval_sort_third / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 566 | 1.7 |
| 2 | PASS | — | 1 | 0 | 569 | 1.4 |
| 3 | PASS | ×1 | 1 | 0 | 566 | 1.6 |
| 4 | PASS | — | 1 | 0 | 571 | 1.4 |
| 5 | PASS | ×1 | 1 | 0 | 569 | 1.4 |
| 6 | PASS | ×1 | 1 | 0 | 566 | 1.6 |
| 7 | PASS | — | 1 | 0 | 567 | 1.4 |
| 8 | PASS | — | 1 | 0 | 577 | 1.4 |
| 9 | PASS | — | 1 | 0 | 567 | 1.4 |
| 10 | PASS | ×1 | 2 | 1 | 1133 | 3.0 |

### spider_concert_hall / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 6293 | 7.6 |
| 2 | PASS | ×1 | 17 | 2 | 6218 | 7.4 |
| 3 | PASS | ×1 | 17 | 2 | 6390 | 7.8 |
| 4 | PASS | ×1 | 21 | 3 | 8311 | 10.2 |
| 5 | PASS | ×1 | 17 | 2 | 6350 | 8.2 |
| 6 | PASS | ×1 | 17 | 2 | 6470 | 8.4 |
| 7 | PASS | — | 17 | 2 | 6392 | 8.4 |
| 8 | PASS | ×1 | 17 | 2 | 6280 | 8.9 |
| 9 | PASS | — | 17 | 2 | 6245 | 8.8 |
| 10 | PASS | ×1 | 17 | 2 | 6432 | 8.8 |

### spider_concert_hall / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 399 | 0.9 |
| 2 | PASS | — | 1 | 0 | 399 | 1.4 |
| 3 | PASS | ×1 | 1 | 0 | 399 | 0.9 |
| 4 | PASS | — | 1 | 0 | 399 | 0.9 |
| 5 | PASS | ×1 | 1 | 0 | 399 | 1.0 |
| 6 | PASS | — | 1 | 0 | 399 | 1.1 |
| 7 | PASS | — | 1 | 0 | 399 | 1.2 |
| 8 | PASS | ×1 | 1 | 0 | 399 | 1.0 |
| 9 | PASS | — | 1 | 0 | 399 | 1.0 |
| 10 | PASS | — | 1 | 0 | 399 | 1.3 |

### spider_student_advisor / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 5713 | 7.4 |
| 2 | PASS | ×1 | 17 | 2 | 5748 | 7.0 |
| 3 | PASS | ×1 | 21 | 3 | 7405 | 7.2 |
| 4 | PASS | ×1 | 17 | 2 | 5490 | 10.3 |
| 5 | PASS | ×1 | 21 | 3 | 7294 | 9.2 |
| 6 | PASS | ×1 | 17 | 2 | 5728 | 7.5 |
| 7 | PASS | ×1 | 17 | 2 | 5608 | 7.6 |
| 8 | PASS | ×1 | 17 | 2 | 5626 | 9.7 |
| 9 | PASS | ×1 | 17 | 2 | 5769 | 7.2 |
| 10 | PASS | ×1 | 21 | 3 | 7223 | 8.0 |

### spider_student_advisor / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 341 | 0.9 |
| 2 | PASS | ×1 | 1 | 0 | 341 | 0.7 |
| 3 | PASS | ×1 | 1 | 0 | 341 | 0.9 |
| 4 | PASS | — | 1 | 0 | 341 | 0.9 |
| 5 | PASS | ×1 | 1 | 0 | 341 | 1.0 |
| 6 | PASS | ×1 | 1 | 0 | 341 | 0.7 |
| 7 | PASS | ×1 | 1 | 0 | 341 | 0.8 |
| 8 | PASS | — | 1 | 0 | 341 | 0.8 |
| 9 | PASS | ×1 | 1 | 0 | 341 | 1.1 |
| 10 | PASS | — | 1 | 0 | 341 | 0.9 |

### toolbench_weather_pipeline / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 7402 | 9.1 |
| 2 | PASS | — | 13 | 1 | 5957 | 8.9 |
| 3 | PASS | ×1 | 17 | 2 | 7562 | 9.8 |
| 4 | PASS | ×1 | 17 | 2 | 7625 | 9.6 |
| 5 | PASS | ×1 | 17 | 2 | 7466 | 10.0 |
| 6 | PASS | ×1 | 21 | 3 | 10035 | 12.6 |
| 7 | PASS | ×1 | 21 | 3 | 10010 | 11.3 |
| 8 | PASS | — | 13 | 1 | 5789 | 8.8 |
| 9 | PASS | ×1 | 17 | 2 | 7650 | 9.8 |
| 10 | PASS | ×1 | 17 | 2 | 7478 | 9.0 |

### toolbench_weather_pipeline / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 547 | 1.1 |
| 2 | PASS | — | 1 | 0 | 547 | 1.2 |
| 3 | PASS | — | 1 | 0 | 547 | 1.0 |
| 4 | PASS | ×1 | 2 | 1 | 1071 | 2.2 |
| 5 | PASS | ×1 | 2 | 1 | 1097 | 2.1 |
| 6 | PASS | ×1 | 1 | 0 | 547 | 1.1 |
| 7 | PASS | ×1 | 1 | 0 | 547 | 1.4 |
| 8 | PASS | — | 1 | 0 | 547 | 1.1 |
| 9 | PASS | ×1 | 2 | 1 | 1093 | 2.2 |
| 10 | PASS | ×1 | 2 | 1 | 1099 | 2.4 |

## Failures

**toolbench_weather_pipeline / MCP**
- trial 7: ORACLE_FAIL [noise×1]

