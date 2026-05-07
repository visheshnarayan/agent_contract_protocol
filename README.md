# Agent Contract Protocol (ACP)

ACP is a session-layer protocol for LLM agent interactions. It wraps agent calls in a stateful session with a deterministic execution oracle that must pass before an answer is committed.

---

## Repository Structure

```
.
├── acp/                        # Core protocol library
│   ├── primitives.py           # Types: Contract, ErrorObject, SessionMetrics, FSM states
│   ├── fsm.py                  # 8-state session FSM
│   ├── ccs.py                  # Central Contract Store — in-memory session registry
│   ├── session.py              # ACPSession orchestrator
│   ├── backend.py              # LLM backend abstraction (Anthropic, Ollama, LM Studio)
│   ├── logger.py               # Structured run logging
│   ├── agents/
│   │   ├── requesting.py       # RequestingAgent
│   │   └── responding.py       # RespondingAgent
│   └── noise/
│       └── injector.py         # Fault injector: SEMANTIC_CORRUPTION, MISSING_FIELD, SYNTAX_ERROR
│
├── baseline/
│   └── mcp_session.py          # Stateless MCP baseline
│
├── scenarios/                  # Benchmark scenarios with deterministic execution oracles
│   ├── dataset_scenarios.py    # HumanEval (5) + Spider (5) + ToolBench (1)
│   ├── scenarios_v2.py         # 20 domain scenarios
│   ├── pipeline_scenarios.py   # Multi-step dependency chains
│   ├── adversarial_scenarios.py
│   ├── depth_scenarios.py
│   └── scenario_a–g.py
│
├── mcp_server/
│   ├── server.py               # MCP protocol server
│   ├── ccs_server.py           # CCS server
│   ├── client.py
│   └── agent.py
│
├── experiments/
│   ├── runner.py               # Single trial execution
│   ├── sweep.py                # Parameter grid (ε × scenarios × protocols)
│   ├── graphs.py               # Plot generation
│   ├── report.py               # CSV export
│   ├── token_accounting.py     # Token cost analysis
│   └── log.json                # Run registry
│
├── tests/
│   ├── test_protocol.py        # Unit tests — no API calls (~5s)
│   └── test_integration.py     # End-to-end tests — requires API key (~2–5 min)
│
├── docs/
│   ├── PROTOCOL_DESIGN.md
│   ├── EXPERIMENT_METHODOLOGY.md
│   ├── BENCHMARK_RESULTS.md
│   ├── IMPLEMENTATION.md
│   └── ACP_ANALYSIS.md
│
├── results/
│   ├── v5_single_step_sweep/   # 14 figures + generate_plots.py
│   ├── v8_pipeline_depth/      # 4 figures + generate_plots.py
│   ├── v7b_formalizability/    # 3 figures + generate_plots.py
│   ├── token_accounting/       # metrics.json + figure
│   ├── paper_figures/          # 11 PNGs
│   └── raw_runs/               # 119 timestamped run directories
│
├── run_tests.py
├── run_experiments.py
├── analyze_runs.py
└── pyproject.toml
```

---

## Setup

Requires Python ≥ 3.11 and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
export ANTHROPIC_API_KEY=sk-ant-...
```

---

## Experiments

### V4 — ε = 1.0, 5 trials per group

```bash
uv run python3 run_tests.py benchmark \
  --backend anthropic --trials 5 --noise 1.0 \
  --label v4-fp-mech-code \
  --scenarios humaneval_has_close_elements humaneval_derivative humaneval_fib4 \
  --noise-per-session --semantic-noise-only

uv run python3 run_tests.py benchmark \
  --backend anthropic --trials 5 --noise 1.0 \
  --label v4-fp-mech-sql \
  --scenarios spider_department_budget spider_product_popularity spider_employee_manager \
  --noise-per-session --semantic-noise-only

uv run python3 run_tests.py benchmark \
  --backend anthropic --trials 5 --noise 1.0 \
  --label v4-fp-mech-tool \
  --scenarios toolbench_weather_pipeline \
  --noise-per-session --semantic-noise-only
```

### V5 — 11 scenarios × 6 ε levels × 10 trials

```bash
for EPS in 0.0 0.2 0.4 0.6 0.8 1.0; do
  uv run python3 run_tests.py benchmark \
    --backend anthropic --trials 10 --noise $EPS \
    --label v5-sem-eps${EPS} \
    --scenarios humaneval_has_close_elements humaneval_sort_third \
      spider_concert_hall spider_student_advisor toolbench_weather_pipeline \
      humaneval_fib4 humaneval_derivative humaneval_circular_shift \
      spider_employee_manager spider_department_budget spider_product_popularity \
    --noise-per-session --semantic-noise-only
done

# Regenerate figures
cd results/v5_single_step_sweep && uv run python3 generate_plots.py
# Or from fresh runs:
uv run python3 analyze_runs.py --label-prefix v5-sem --output results/v5_single_step_sweep
```

### V8 — Pipeline depth, k ∈ {1,2,3,4}, ε ∈ {0.0, 0.2, 0.4, 0.6}, 10 trials

```bash
uv run python3 run_tests.py benchmark \
  --backend anthropic --trials 10 \
  --label v8-depth \
  --scenarios depth_code_chain_4step \
  --noise-sweep 0.0 0.2 0.4 0.6 \
  --noise-per-session --semantic-noise-only

cd results/v8_pipeline_depth && uv run python3 generate_plots.py
```

### V7b — Open-ended tasks, LLM-as-judge verifier

```bash
uv run python3 run_tests.py benchmark \
  --backend anthropic --trials 3 \
  --label v7b-baseline \
  --scenarios open_ended_explanation open_ended_docstring \
  --noise 0.0 --noise-per-session --semantic-noise-only

uv run python3 run_tests.py benchmark \
  --backend anthropic --trials 3 \
  --label v7b-eps04 \
  --scenarios open_ended_explanation open_ended_docstring \
  --noise 0.4 --noise-per-session --semantic-noise-only

cd results/v7b_formalizability && uv run python3 generate_plots.py
```

---

## Tests

```bash
uv run pytest tests/test_protocol.py -v      # no API calls
uv run pytest tests/test_integration.py -v  # requires API key
```

---

## Session FSM

```
INIT → NEGOTIATING → AGREED → EXECUTING ⇄ HOLD
                                   ↓
                               VERIFYING → COMMITTED  ✓
                                   ↓
                              EXECUTING ← (retry < limit)
                                   ↓
                               ABORTED  ✗  (retry ≥ limit)
```

---

## Noise Types

| Type | Mutation |
|---|---|
| `SEMANTIC_CORRUPTION` | Correct structure, wrong values |
| `MISSING_FIELD` | Drops a required field |
| `SYNTAX_ERROR` | Malforms the response |

V5 and V8 use `--semantic-noise-only`.

---

## Scenarios

| Scenario | Source | Oracle |
|---|---|---|
| `humaneval_has_close_elements` | HumanEval #0 | Python exec |
| `humaneval_sort_third` | HumanEval #33 | Python exec |
| `humaneval_fib4` | HumanEval #46 | Python exec |
| `humaneval_derivative` | HumanEval #62 | Python exec |
| `humaneval_circular_shift` | HumanEval #65 | Python exec |
| `spider_concert_hall` | Spider | SQLite |
| `spider_student_advisor` | Spider | SQLite |
| `spider_employee_manager` | Spider | SQLite |
| `spider_department_budget` | Spider | SQLite |
| `spider_product_popularity` | Spider | SQLite |
| `toolbench_weather_pipeline` | ToolBench | Tool sequence |

---

## Results

| File | Contents |
|---|---|
| `v5_single_step_sweep/fp_rate.png` | FPR vs. ε |
| `v5_single_step_sweep/confusion_breakdown.png` | TP/FP/TN/FN per protocol |
| `v5_single_step_sweep/fp_by_scenario_eps06.png` | Per-scenario FPR at ε = 0.6 |
| `v5_single_step_sweep/pipeline_breakeven.png` | Token cost by pipeline depth |
| `v8_pipeline_depth/yield_vs_depth.png` | Pipeline yield vs. depth |
| `v8_pipeline_depth/cascade_position.png` | First FP step distribution |
| `v7b_formalizability/tcr_comparison.png` | TCR comparison on open-ended tasks |
| `token_accounting/token_breakdown.png` | Token cost per protocol and phase |
