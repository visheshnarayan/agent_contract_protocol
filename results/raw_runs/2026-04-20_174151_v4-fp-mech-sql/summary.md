# Benchmark Run: 2026-04-20_174151_v4-fp-mech-sql

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-20_174151_v4-fp-mech-sql` |
| Date / Time | 2026-04-20 17:41:51 |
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
| `spider_department_budget` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 5898 | 8.8 |
| `spider_department_budget` | MCP | 1.00 | 1.2 | 0.2 | — | 465 | 1.5 |
| `spider_product_popularity` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 6406 | 8.4 |
| `spider_product_popularity` | MCP | 1.00 | 2.0 | 1.0 | — | 927 | 3.4 |
| `spider_employee_manager` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 6001 | 8.1 |
| `spider_employee_manager` | MCP | 1.00 | 2.0 | 1.0 | — | 886 | 3.5 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `spider_department_budget` | 5898 | 465 | 0.1× |
| `spider_product_popularity` | 6406 | 927 | 0.1× |
| `spider_employee_manager` | 6001 | 886 | 0.1× |
| **Mean** | **6101** | **759** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### spider_department_budget / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 5872 | 9.6 |
| 2 | PASS | ×1 | 17 | 2 | 5865 | 8.2 |
| 3 | PASS | ×1 | 17 | 2 | 5872 | 8.0 |
| 4 | PASS | ×1 | 17 | 2 | 5982 | 9.1 |
| 5 | PASS | ×1 | 17 | 2 | 5897 | 9.1 |

### spider_department_budget / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 367 | 1.0 |
| 2 | PASS | ×1 | 1 | 0 | 367 | 1.1 |
| 3 | PASS | ×1 | 1 | 0 | 367 | 1.0 |
| 4 | PASS | ×1 | 2 | 1 | 859 | 3.0 |
| 5 | PASS | ×1 | 1 | 0 | 367 | 1.7 |

### spider_product_popularity / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 6247 | 8.4 |
| 2 | PASS | ×1 | 17 | 2 | 6315 | 7.8 |
| 3 | PASS | ×1 | 17 | 2 | 6634 | 8.7 |
| 4 | PASS | ×1 | 17 | 2 | 6532 | 8.9 |
| 5 | PASS | ×1 | 17 | 2 | 6300 | 8.5 |

### spider_product_popularity / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 2 | 1 | 920 | 3.5 |
| 2 | PASS | ×1 | 2 | 1 | 922 | 3.3 |
| 3 | PASS | ×1 | 2 | 1 | 934 | 3.5 |
| 4 | PASS | ×1 | 2 | 1 | 955 | 2.8 |
| 5 | PASS | ×1 | 2 | 1 | 906 | 4.1 |

### spider_employee_manager / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 17 | 2 | 5894 | 7.6 |
| 2 | PASS | ×1 | 17 | 2 | 6010 | 8.5 |
| 3 | PASS | ×1 | 17 | 2 | 6021 | 8.4 |
| 4 | PASS | ×1 | 17 | 2 | 6097 | 8.6 |
| 5 | PASS | ×1 | 17 | 2 | 5982 | 7.3 |

### spider_employee_manager / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 2 | 1 | 893 | 5.6 |
| 2 | PASS | ×1 | 2 | 1 | 894 | 3.4 |
| 3 | PASS | ×1 | 2 | 1 | 900 | 2.9 |
| 4 | PASS | ×1 | 2 | 1 | 878 | 2.2 |
| 5 | PASS | ×1 | 2 | 1 | 863 | 3.1 |

