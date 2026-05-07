# Benchmark Run: 2026-04-20_180109_v4-fp-mech-sql

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-20_180109_v4-fp-mech-sql` |
| Date / Time | 2026-04-20 18:01:09 |
| Label | v4-fp-mech-sql |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 5 |
| Noise rate (ε) | 1.0 |
| Noise seed base | 42 (seed = base + trial_index) |
| ACP max retries | 3 |
| ACP max negotiation rounds | 3 |
| MCP max retries | 3 |
| MCP helper agent | True |
| MCP rule repair | True |
| Noise model | per_session |
| Scenarios | `spider_department_budget`, `spider_product_popularity`, `spider_employee_manager` |

## Task Completion Rate (TCR) — Overall

| Scenario | ACP TCR | MCP TCR | Δ (ACP − MCP) | Winner |
|---|---|---|---|---|
| `spider_department_budget` | 1.00 | 1.00 | +0.00 | Tied |
| `spider_product_popularity` | 1.00 | 1.00 | +0.00 | Tied |
| `spider_employee_manager` | 1.00 | 1.00 | +0.00 | Tied |
| **Mean** | **1.00** | **1.00** | **+0.00** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `spider_department_budget` | ACP | 5 | 5 | 0 | 1.00 | — |
| `spider_department_budget` | MCP | 5 | 5 | 0 | 1.00 | — |
| `spider_product_popularity` | ACP | 5 | 5 | 0 | 1.00 | — |
| `spider_product_popularity` | MCP | 5 | 5 | 0 | 1.00 | — |
| `spider_employee_manager` | ACP | 5 | 5 | 0 | 1.00 | — |
| `spider_employee_manager` | MCP | 5 | 5 | 0 | 1.00 | — |

## Confusion Matrix

**TP** = committed + oracle passed  **FP** = committed + oracle failed (wrong answer committed — critical MCP risk)  **FN** = aborted + oracle would pass last output (Strictness Tax)  **TN** = aborted + oracle also fails (correct abort)

| Scenario | Protocol | TP | FP | FN | TN | Precision | Recall | FP Rate |
|---|---|---|---|---|---|---|---|---|
| `spider_department_budget` | ACP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_department_budget` | MCP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_product_popularity` | ACP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_product_popularity` | MCP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_employee_manager` | ACP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_employee_manager` | MCP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `spider_department_budget` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 5951 | 8.8 |
| `spider_department_budget` | MCP | 1.00 | 1.4 | 0.4 | — | 560 | 2.3 |
| `spider_product_popularity` | ACP | 1.00 | 18.6 | 2.4 | 2.4 | 7258 | 11.9 |
| `spider_product_popularity` | MCP | 1.00 | 1.8 | 0.8 | — | 820 | 2.8 |
| `spider_employee_manager` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 5983 | 8.8 |
| `spider_employee_manager` | MCP | 1.00 | 1.6 | 0.6 | — | 691 | 2.0 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `spider_department_budget` | 5951 | 560 | 0.1× |
| `spider_product_popularity` | 7258 | 820 | 0.1× |
| `spider_employee_manager` | 5983 | 691 | 0.1× |
| **Mean** | **6397** | **690** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### spider_department_budget / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 5914 | 7.4 |
| 2 | PASS | ×1 | 17 | 2 | 6051 | 9.7 |
| 3 | PASS | ×1 | 17 | 2 | 5921 | 8.2 |
| 4 | PASS | ×1 | 17 | 2 | 5953 | 8.8 |
| 5 | PASS | ×1 | 17 | 2 | 5917 | 10.0 |

### spider_department_budget / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 2 | 1 | 860 | 2.5 |
| 2 | PASS | ×1 | 1 | 0 | 367 | 0.9 |
| 3 | PASS | ×1 | 1 | 0 | 367 | 1.5 |
| 4 | PASS | ×1 | 1 | 0 | 367 | 1.3 |
| 5 | PASS | ×1 | 2 | 1 | 841 | 5.1 |

### spider_product_popularity / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 6642 | 9.4 |
| 2 | PASS | ×1 | 17 | 2 | 6618 | 10.9 |
| 3 | PASS | ×1 | 21 | 3 | 8291 | 9.4 |
| 4 | PASS | ×1 | 21 | 3 | 8208 | 10.8 |
| 5 | PASS | ×1 | 17 | 2 | 6529 | 18.9 |

### spider_product_popularity / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 391 | 1.4 |
| 2 | PASS | ×1 | 2 | 1 | 898 | 3.2 |
| 3 | PASS | ×1 | 2 | 1 | 900 | 2.6 |
| 4 | PASS | ×1 | 2 | 1 | 968 | 3.0 |
| 5 | PASS | ×1 | 2 | 1 | 944 | 3.9 |

### spider_employee_manager / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 5989 | 10.1 |
| 2 | PASS | ×1 | 17 | 2 | 5911 | 8.2 |
| 3 | PASS | ×1 | 17 | 2 | 6048 | 8.4 |
| 4 | PASS | ×1 | 17 | 2 | 5964 | 8.3 |
| 5 | PASS | ×1 | 17 | 2 | 6004 | 8.9 |

### spider_employee_manager / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 2 | 1 | 852 | 2.2 |
| 2 | PASS | ×1 | 2 | 1 | 903 | 3.4 |
| 3 | PASS | ×1 | 2 | 1 | 890 | 2.5 |
| 4 | PASS | ×1 | 1 | 0 | 405 | 1.0 |
| 5 | PASS | ×1 | 1 | 0 | 403 | 0.8 |

