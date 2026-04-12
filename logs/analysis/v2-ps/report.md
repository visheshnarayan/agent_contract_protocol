# ACP vs MCP — Aggregated Analysis Report

Generated: 2026-04-12 02:23:28
Runs aggregated: 9
Noise levels: ['0.00', '0.10', '0.20', '0.30', '0.50']
Scenarios: `humaneval_circular_shift`, `humaneval_derivative`, `humaneval_fib4`, `humaneval_has_close_elements`, `humaneval_sort_third`, `spider_concert_hall`, `spider_department_budget`, `spider_employee_manager`, `spider_product_popularity`, `spider_student_advisor`, `toolbench_weather_pipeline`

## Mean TCR Across All Scenarios

| ε | ACP TCR | MCP TCR | Δ | Winner |
|---|---|---|---|---|
| 0.00 | 1.000 | 1.000 | +0.000 | Tied |
| 0.10 | 1.000 | 1.000 | +0.000 | Tied |
| 0.20 | 0.994 | 0.988 | +0.006 | Tied |
| 0.30 | 0.994 | 0.994 | +0.000 | Tied |
| 0.50 | 1.000 | 0.988 | +0.012 | **ACP** |

## False Positive Rate (Wrong Answers Committed)

| ε | ACP FP Rate | MCP FP Rate | MCP FP Rate / ACP FP Rate |
|---|---|---|---|
| 0.00 | 0.000 | 0.000 | — |
| 0.10 | 0.000 | 0.000 | — |
| 0.20 | 0.000 | 0.013 | ∞ |
| 0.30 | 0.000 | 0.006 | ∞ |
| 0.50 | 0.000 | 0.013 | ∞ |

## Key Findings

- At ε=0.50: ACP TCR=1.00, MCP TCR=0.99 (Δ=+0.01)
- At ε=0.50: ACP FP rate=0.00, MCP FP rate=0.01

## Figures

- **resilience_curves.png**: TCR vs ε for ACP and MCP — overall mean + per scenario
- **confusion_breakdown.png**: TP/FP/FN/TN stacked bars vs ε per protocol
- **fp_rate.png**: FP rate vs ε — fraction of sessions that committed a wrong answer
- **token_efficiency.png**: Avg tokens per trial vs ε — ACP task/overhead split
- **precision_recall.png**: Precision and recall vs ε
