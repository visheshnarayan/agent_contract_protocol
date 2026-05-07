# Benchmark Run: 2026-04-21_014619_v4-fp-mech-sql

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-21_014619_v4-fp-mech-sql` |
| Date / Time | 2026-04-21 01:46:19 |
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
| `spider_department_budget` | 1.00 | 0.00 | +1.00 | **ACP** |
| `spider_product_popularity` | 1.00 | 0.00 | +1.00 | **ACP** |
| `spider_employee_manager` | 1.00 | 0.00 | +1.00 | **ACP** |
| **Mean** | **1.00** | **0.00** | **+1.00** | |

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
| `spider_department_budget` | MCP | 0 | 5 | 0 | 0 | 0.00 | — | 1.00 |
| `spider_product_popularity` | ACP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_product_popularity` | MCP | 0 | 5 | 0 | 0 | 0.00 | — | 1.00 |
| `spider_employee_manager` | ACP | 5 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_employee_manager` | MCP | 0 | 5 | 0 | 0 | 0.00 | — | 1.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `spider_department_budget` | ACP | 1.00 | 21.0 | 3.0 | 3.0 | 7698 | 8.9 |
| `spider_department_budget` | MCP | 0.00 | 1.0 | 0.0 | — | 367 | 1.8 |
| `spider_product_popularity` | ACP | 1.00 | 20.2 | 2.8 | 2.8 | 7843 | 9.5 |
| `spider_product_popularity` | MCP | 0.00 | 1.0 | 0.0 | — | 391 | 1.0 |
| `spider_employee_manager` | ACP | 1.00 | 17.8 | 2.2 | 2.2 | 6242 | 8.5 |
| `spider_employee_manager` | MCP | 0.00 | 1.0 | 0.0 | — | 404 | 1.3 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `spider_department_budget` | 7698 | 367 | 0.0× |
| `spider_product_popularity` | 7843 | 391 | 0.0× |
| `spider_employee_manager` | 6242 | 404 | 0.1× |
| **Mean** | **7261** | **387** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### spider_department_budget / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 7654 | 8.8 |
| 2 | PASS | ×1 | 21 | 3 | 7706 | 10.1 |
| 3 | PASS | ×1 | 21 | 3 | 7750 | 8.1 |
| 4 | PASS | ×1 | 21 | 3 | 7681 | 9.6 |
| 5 | PASS | ×1 | 21 | 3 | 7701 | 7.7 |

### spider_department_budget / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 367 | 5.2 |
| 2 | PASS | ×1 | 1 | 0 | 367 | 0.9 |
| 3 | PASS | ×1 | 1 | 0 | 367 | 0.9 |
| 4 | PASS | ×1 | 1 | 0 | 367 | 0.7 |
| 5 | PASS | ×1 | 1 | 0 | 367 | 1.1 |

### spider_product_popularity / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 8165 | 9.1 |
| 2 | PASS | ×1 | 21 | 3 | 8150 | 9.1 |
| 3 | PASS | ×1 | 21 | 3 | 8348 | 9.6 |
| 4 | PASS | ×1 | 21 | 3 | 8070 | 10.8 |
| 5 | PASS | ×1 | 17 | 2 | 6481 | 8.6 |

### spider_product_popularity / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 391 | 0.7 |
| 2 | PASS | ×1 | 1 | 0 | 391 | 1.5 |
| 3 | PASS | ×1 | 1 | 0 | 391 | 0.9 |
| 4 | PASS | ×1 | 1 | 0 | 391 | 0.8 |
| 5 | PASS | ×1 | 1 | 0 | 391 | 1.2 |

### spider_employee_manager / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 21 | 3 | 7602 | 11.1 |
| 2 | PASS | ×1 | 17 | 2 | 5872 | 8.0 |
| 3 | PASS | ×1 | 17 | 2 | 5881 | 6.9 |
| 4 | PASS | ×1 | 17 | 2 | 5898 | 8.7 |
| 5 | PASS | ×1 | 17 | 2 | 5956 | 7.9 |

### spider_employee_manager / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | ×1 | 1 | 0 | 405 | 0.7 |
| 2 | PASS | ×1 | 1 | 0 | 403 | 0.9 |
| 3 | PASS | ×1 | 1 | 0 | 405 | 0.6 |
| 4 | PASS | ×1 | 1 | 0 | 403 | 3.3 |
| 5 | PASS | ×1 | 1 | 0 | 403 | 0.8 |

## Failures

**spider_department_budget / MCP**
- trial 1: ORACLE_FAIL [noise×1]
- trial 2: ORACLE_FAIL [noise×1]
- trial 3: ORACLE_FAIL [noise×1]
- trial 4: ORACLE_FAIL [noise×1]
- trial 5: ORACLE_FAIL [noise×1]

**spider_product_popularity / MCP**
- trial 1: ORACLE_FAIL [noise×1]
- trial 2: ORACLE_FAIL [noise×1]
- trial 3: ORACLE_FAIL [noise×1]
- trial 4: ORACLE_FAIL [noise×1]
- trial 5: ORACLE_FAIL [noise×1]

**spider_employee_manager / MCP**
- trial 1: ORACLE_FAIL [noise×1]
- trial 2: ORACLE_FAIL [noise×1]
- trial 3: ORACLE_FAIL [noise×1]
- trial 4: ORACLE_FAIL [noise×1]
- trial 5: ORACLE_FAIL [noise×1]

