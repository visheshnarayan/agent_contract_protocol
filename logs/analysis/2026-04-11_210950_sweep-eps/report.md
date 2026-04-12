# ACP vs MCP — Aggregated Analysis Report

Generated: 2026-04-11 21:09:51
Runs aggregated: 5
Noise levels: ['0.00', '0.10', '0.20', '0.30', '0.50']
Scenarios: `humaneval_has_close_elements`, `humaneval_sort_third`, `spider_concert_hall`, `spider_student_advisor`, `toolbench_weather_pipeline`

## Mean TCR Across All Scenarios

| ε | ACP TCR | MCP TCR | Δ | Winner |
|---|---|---|---|---|
| 0.00 | 1.000 | 1.000 | +0.000 | Tied |
| 0.10 | 1.000 | 1.000 | +0.000 | Tied |
| 0.20 | 1.000 | 1.000 | +0.000 | Tied |
| 0.30 | 0.800 | 0.960 | -0.160 | **MCP** |
| 0.50 | 0.640 | 0.960 | -0.320 | **MCP** |

## False Positive Rate (Wrong Answers Committed)

| ε | ACP FP Rate | MCP FP Rate | MCP FP Rate / ACP FP Rate |
|---|---|---|---|
| 0.00 | 0.000 | 0.000 | — |
| 0.10 | 0.000 | 0.000 | — |
| 0.20 | 0.000 | 0.000 | — |
| 0.30 | 0.000 | 0.040 | ∞ |
| 0.50 | 0.000 | 0.040 | ∞ |

## Key Findings

- At ε=0.50: ACP TCR=0.64, MCP TCR=0.96 (Δ=-0.32)
- At ε=0.50: ACP FP rate=0.00, MCP FP rate=0.04

## Figures

- **resilience_curves.png**: TCR vs ε for ACP and MCP — overall mean + per scenario
- **confusion_breakdown.png**: TP/FP/FN/TN stacked bars vs ε per protocol
- **fp_rate.png**: FP rate vs ε — fraction of sessions that committed a wrong answer
- **token_efficiency.png**: Avg tokens per trial vs ε — ACP task/overhead split
- **precision_recall.png**: Precision and recall vs ε
