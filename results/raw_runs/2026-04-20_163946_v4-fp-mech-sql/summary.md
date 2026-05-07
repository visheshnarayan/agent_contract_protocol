# Benchmark Run: 2026-04-20_163946_v4-fp-mech-sql

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-20_163946_v4-fp-mech-sql` |
| Date / Time | 2026-04-20 16:39:46 |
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
| `spider_department_budget` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 5932 | 8.5 |
| `spider_department_budget` | MCP | 1.00 | 1.4 | 0.4 | — | 560 | 1.8 |
| `spider_product_popularity` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 6433 | 9.6 |
| `spider_product_popularity` | MCP | 1.00 | 1.6 | 0.6 | — | 706 | 2.3 |
| `spider_employee_manager` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 5958 | 8.9 |
| `spider_employee_manager` | MCP | 1.00 | 1.8 | 0.8 | — | 792 | 2.5 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `spider_department_budget` | 5932 | 560 | 0.1× |
| `spider_product_popularity` | 6433 | 706 | 0.1× |
| `spider_employee_manager` | 5958 | 792 | 0.1× |
| **Mean** | **6108** | **686** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### spider_department_budget / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 5876 | 8.2 |
| 2 | PASS | ×1 | 17 | 2 | 5984 | 9.3 |
| 3 | PASS | ×1 | 17 | 2 | 5846 | 7.6 |
| 4 | PASS | ×1 | 17 | 2 | 5951 | 8.4 |
| 5 | PASS | ×1 | 17 | 2 | 6005 | 8.9 |

### spider_department_budget / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 367 | 0.9 |
| 2 | PASS | ×1 | 2 | 1 | 857 | 3.0 |
| 3 | PASS | ×1 | 2 | 1 | 842 | 3.1 |
| 4 | PASS | ×1 | 1 | 0 | 367 | 0.8 |
| 5 | PASS | ×1 | 1 | 0 | 367 | 1.0 |

### spider_product_popularity / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 6257 | 9.2 |
| 2 | PASS | ×1 | 17 | 2 | 6465 | 11.9 |
| 3 | PASS | ×1 | 17 | 2 | 6610 | 9.5 |
| 4 | PASS | ×1 | 17 | 2 | 6541 | 9.4 |
| 5 | PASS | ×1 | 17 | 2 | 6290 | 8.3 |

### spider_product_popularity / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 2 | 1 | 925 | 2.9 |
| 2 | PASS | ×1 | 2 | 1 | 905 | 3.2 |
| 3 | PASS | ×1 | 1 | 0 | 391 | 1.1 |
| 4 | PASS | ×1 | 1 | 0 | 391 | 0.9 |
| 5 | PASS | ×1 | 2 | 1 | 920 | 3.2 |

### spider_employee_manager / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 5925 | 9.1 |
| 2 | PASS | ×1 | 17 | 2 | 5906 | 9.3 |
| 3 | PASS | ×1 | 17 | 2 | 6037 | 9.7 |
| 4 | PASS | ×1 | 17 | 2 | 5923 | 7.7 |
| 5 | PASS | ×1 | 17 | 2 | 5997 | 8.6 |

### spider_employee_manager / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 2 | 1 | 885 | 2.7 |
| 2 | PASS | ×1 | 2 | 1 | 892 | 3.0 |
| 3 | PASS | ×1 | 1 | 0 | 403 | 0.9 |
| 4 | PASS | ×1 | 2 | 1 | 890 | 2.8 |
| 5 | PASS | ×1 | 2 | 1 | 892 | 2.9 |

