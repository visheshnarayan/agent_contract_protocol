# V8 Depth Experiment — 2026-05-06_014335_v8-depth-v8-smoke

## Parameters

| Parameter | Value |
|---|---|
| Noise levels | 0.2 |
| Trials per cell | 2 |
| Backend | anthropic |
| Chain | depth_code_chain (hce→agc→fcp→sc) |
| Date | 2026-05-06 |

## Pipeline Yield vs Depth

| Protocol | ε | k=1 | k=2 | k=3 | k=4 | theo k=1 | theo k=4 |
|---|---|---|---|---|---|---|---|
| ACP | 0.2 | 1.000 | 1.000 | 1.000 | 0.500 | 0.800 | 0.410 |
| MCP | 0.2 | 1.000 | 1.000 | 0.500 | 0.500 | 0.800 | 0.410 |

## ACP–MCP Yield Gap at Each Depth

| ε | gap k=1 | gap k=2 | gap k=3 | gap k=4 |
|---|---|---|---|---|
| 0.2 | +0.000 | +0.000 | +0.500 | +0.000 |

## Tokens Until First FP (MCP only)

| ε | Mean tokens | Trials with FP |
|---|---|---|
| 0.2 | 1881 | 1/2 |

