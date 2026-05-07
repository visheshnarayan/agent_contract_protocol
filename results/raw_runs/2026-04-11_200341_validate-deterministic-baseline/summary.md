# Benchmark Run: 2026-04-11_200341_validate-deterministic-baseline

## Parameters

| Parameter | Value |
|---|---|
| Run ID | `2026-04-11_200341_validate-deterministic-baseline` |
| Date / Time | 2026-04-11 20:03:41 |
| Label | validate-deterministic-baseline |
| Backend | anthropic |
| Model | backend default |
| Trials per (scenario × protocol) | 3 |
| Noise rate (ε) | 0.0 |
| Noise seed base | 42 (seed = base + trial_index) |
| ACP max retries | 3 |
| ACP max negotiation rounds | 3 |
| MCP max retries | 3 |
| MCP helper agent | True |
| MCP rule repair | True |
| Scenarios | `humaneval_has_close_elements`, `spider_concert_hall` |

## Task Completion Rate (TCR) — Overall

| Scenario | ACP TCR | MCP TCR | Δ (ACP − MCP) | Winner |
|---|---|---|---|---|
| `humaneval_has_close_elements` | 1.00 | 0.00 | +1.00 | **ACP** |
| `spider_concert_hall` | 1.00 | 1.00 | +0.00 | Tied |
| **Mean** | **1.00** | **0.50** | **+0.50** | |

## Noise-Conditioned TCR

TCR split by whether noise actually fired in that trial. `noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired.

| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |
|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 3 | 0 | 3 | — | 1.00 |
| `humaneval_has_close_elements` | MCP | 3 | 0 | 3 | — | 1.00 |
| `spider_concert_hall` | ACP | 3 | 0 | 3 | — | 1.00 |
| `spider_concert_hall` | MCP | 3 | 0 | 3 | — | 1.00 |

## Confusion Matrix

**TP** = committed + oracle passed  **FP** = committed + oracle failed (wrong answer committed — critical MCP risk)  **FN** = aborted + oracle would pass last output (Strictness Tax)  **TN** = aborted + oracle also fails (correct abort)

| Scenario | Protocol | TP | FP | FN | TN | Precision | Recall | FP Rate |
|---|---|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 3 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `humaneval_has_close_elements` | MCP | 0 | 3 | 0 | 0 | 0.00 | — | 1.00 |
| `spider_concert_hall` | ACP | 3 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |
| `spider_concert_hall` | MCP | 3 | 0 | 0 | 0 | 1.00 | 1.00 | 0.00 |

## Full Metrics

| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |
|---|---|---|---|---|---|---|---|
| `humaneval_has_close_elements` | ACP | 1.00 | 21.0 | 3.0 | 3.0 | 9161 | 8.7 |
| `humaneval_has_close_elements` | MCP | 0.00 | 1.0 | 0.0 | — | 472 | 1.2 |
| `spider_concert_hall` | ACP | 1.00 | 17.0 | 2.0 | 2.0 | 6280 | 8.6 |
| `spider_concert_hall` | MCP | 1.00 | 1.0 | 0.0 | — | 399 | 1.2 |

## Token Efficiency

| Scenario | ACP Tokens | MCP Tokens | MCP overhead |
|---|---|---|---|
| `humaneval_has_close_elements` | 9161 | 472 | 0.1× |
| `spider_concert_hall` | 6280 | 399 | 0.1× |
| **Mean** | **7721** | **436** | **0.1×** |

## Per-Trial Log

Each row is one session. `noise` = corruptions injected that trial.

### humaneval_has_close_elements / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 21 | 3 | 9002 | 8.6 |
| 2 | PASS | — | 21 | 3 | 9052 | 8.6 |
| 3 | PASS | — | 21 | 3 | 9430 | 9.1 |

### humaneval_has_close_elements / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 472 | 1.0 |
| 2 | PASS | — | 1 | 0 | 472 | 1.4 |
| 3 | PASS | — | 1 | 0 | 472 | 1.2 |

### spider_concert_hall / ACP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 17 | 2 | 6191 | 8.0 |
| 2 | PASS | — | 17 | 2 | 6333 | 8.9 |
| 3 | PASS | — | 17 | 2 | 6316 | 8.8 |

### spider_concert_hall / MCP

| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |
|---|---|---|---|---|---|---|
| 1 | PASS | — | 1 | 0 | 399 | 1.3 |
| 2 | PASS | — | 1 | 0 | 399 | 1.2 |
| 3 | PASS | — | 1 | 0 | 399 | 1.0 |

## Failures

**humaneval_has_close_elements / MCP**
- trial 1: ORACLE_FAIL [no noise]
- trial 2: ORACLE_FAIL [no noise]
- trial 3: ORACLE_FAIL [no noise]

