# Agent Contract Protocol (ACP)

Proof-of-concept implementation for the EMNLP 2026 position paper:
**"Position: Reliability Is a Necessary Requirement for the Agentic Web"**

**Preprint:** https://arxiv.org/html/2612.16953v1

---

## What This Is

Current multi-agent protocols (MCP, A2A) treat every agent interaction as a **stateless HTTP call**.
This works for single-turn tool use but breaks down for multi-step workflows where a failure drops all accumulated context and retries are blind.

ACP adds a **session layer** that gives agents three guarantees:

| Primitive | What it does |
|---|---|
| **Persistent Context Handle** | A `SessionID` + Central Contract Store (CCS) that survives agent crashes |
| **The Error Primitive** | Structured `ErrorObject` that keeps the session alive on failure and tells the agent *exactly* what went wrong |
| **Deterministic Task Bounds** | `BEGIN_TASK` / `END_TASK` with a finite retry budget; only two terminal states (COMMITTED ✓ or ABORTED ✗) |

The key experimental result: under **semantic noise** (plausible-but-wrong outputs that look structurally valid), MCP commits wrong answers at a rate proportional to ε. ACP's execution-based oracle catches all of them. **FP rate is the differentiator, not TCR.**

---

## Quickstart

```bash
export ANTHROPIC_API_KEY=sk-ant-...
uv sync

# Interactive demo — full ACP session lifecycle with FSM trace
uv run python3 main.py demo --noise 0.2

# Single scenario comparison
uv run python3 main.py scenario --name spider_department_budget --noise 0.3 --trials 3

# Streamlit debugger — step-through FSM visualization
uv run streamlit run ui/app.py
```

---

## Repository Structure

```
acp_implementation/
│
├── acp/                        # Core protocol library
│   ├── primitives.py           # All types: Contract, ErrorObject, SessionMetrics, FSM states
│   ├── fsm.py                  # 8-state session FSM (Figure 3 of paper)
│   ├── ccs.py                  # Central Contract Store — in-memory session registry
│   ├── session.py              # ACPSession orchestrator — mediates all agent exchanges
│   ├── backend.py              # LLM backend abstraction (Anthropic, Ollama, LM Studio)
│   ├── logger.py               # Structured run logging
│   └── agents/
│       ├── base.py             # Shared token tracking, API plumbing
│       ├── requesting.py       # RequestingAgent — proposes contracts, verifies results
│       └── responding.py       # RespondingAgent — interprets contracts, executes, self-corrects
│
├── acp/noise/
│   └── injector.py             # Fault injector: MISSING_FIELD, SYNTAX_ERROR, SEMANTIC_CORRUPTION, ...
│
├── baseline/
│   └── mcp_session.py          # Stateless MCP simulation — the comparison baseline
│
├── scenarios/                  # 31 benchmark scenarios (deterministic execution oracles)
│   ├── dataset_scenarios.py    # HumanEval (5) + Spider (5) + ToolBench (1) — SQL/code/tool execution
│   ├── scenarios_v2.py         # 20 new scenarios: infra, data-eng, API, business domains
│   ├── scenario_a–g.py         # Original paper scenarios (Appendix A/B + extensions)
│   └── __init__.py             # ALL_SCENARIOS registry (31 total)
│
├── tests/
│   ├── test_protocol.py        # Unit tests — zero LLM, fast (~5s)
│   └── test_integration.py     # End-to-end tests — requires API key (~2–5 min)
│
├── ui/
│   ├── app.py                  # Streamlit debugger (FSM diagram, agent chat, metrics)
│   └── runner.py               # Thread-based session runner for step-through UI
│
├── experiments/                # Research pipeline modules
│   ├── runner.py               # ExperimentRunner — single trial execution
│   ├── sweep.py                # SweepRunner — parameter grid (ε × scenarios × protocols)
│   ├── scientist.py            # ScientistAgent — Claude-powered sweep analysis
│   ├── graphs.py               # GraphGenerator — resilience curves, FP rate, confusion matrix
│   ├── devlog.py               # DevlogAgent — git-aware changelog automation
│   ├── report.py               # Table formatters and CSV export
│   └── log.md                  # Experiment changelog (append-only)
│
├── docs/                       # Design documentation
│   ├── IMPLEMENTATION.md       # Codebase walkthrough
│   ├── PROTOCOL_DESIGN.md      # Wire format, CCS placement, next steps
│   ├── EXPERIMENT_METHODOLOGY.md  # Oracle design, noise models, confusion matrix
│   ├── BENCHMARK_RESULTS.md    # Current experimental results
│   ├── INTERVIEW_OVERVIEW.md   # Project pitch and talking points
│   ├── NEGOTIATION_DESIGN.md   # Criticality-gated negotiation design
│   └── ACP_ANALYSIS.md         # Prior art, limitations, directed intent graphs
│
├── devlog/
│   └── DEV_LOG.md              # Chronological change history with before/after results
│
├── logs/                       # Benchmark output (gitignored)
│   ├── runs/<timestamp>/       # Per-run: params.json, results_agg.csv, summary.md
│   └── analysis/<label>/       # Per-analysis: resilience_curves.png, fp_rate.png, ...
│
├── main.py                     # Demo CLI (demo, scenario, compare modes)
├── run_tests.py                # Benchmark runner (unit / integration / benchmark modes)
├── run_experiments.py          # Declarative experiment registry and runner
├── analyze_runs.py             # Post-run aggregation and graph generation
└── orchestrate.py              # Autonomous orchestration loop (sweep → analyze → iterate)
```

---

## Running Experiments

### Option A — Declarative registry (recommended)

```bash
# See all experiments and status
uv run python3 run_experiments.py list

# Run FP mechanism validation (fast: 3 scenarios × 5 trials)
uv run python3 run_experiments.py run --version v4

# Run full semantic noise sweep (the paper's primary figure)
uv run python3 run_experiments.py run --version v5

# Generate graphs for a completed version group
uv run python3 run_experiments.py analyze v5
```

### Option B — Direct benchmark runner

```bash
# Single benchmark run
uv run python3 run_tests.py benchmark \
  --backend anthropic --trials 10 \
  --noise 0.5 --noise-per-session --semantic-noise-only \
  --label my-run \
  --scenarios humaneval_derivative spider_department_budget

# Aggregate multiple runs into graphs
uv run python3 analyze_runs.py --label-prefix my-run --output logs/analysis/my-run
```

### Option C — Autonomous orchestration loop

```bash
# Runs sweep → graphs → scientist analysis → devlog update in a loop
uv run python3 orchestrate.py --backend anthropic --iterations 3
```

---

## Key Design Decisions

| Decision | Rationale |
|---|---|
| Deterministic oracle (exec / SQLite) | Eliminates evaluator asymmetry — ACP and MCP judged by identical criterion |
| Semantic noise (`SEMANTIC_CORRUPTION`) | Structural noise is recoverable by blind retry; semantic noise exposes MCP's lack of verification |
| Per-session noise cap | Gives both protocols equal corruption events regardless of session length |
| `temperature=0.3`, `claude-sonnet-4-6` | Consistent capability baseline; slight determinism without eliminating correction ability |
| Seed formula: `42 + trial + hash(scenario)` | Prevents seed correlation (all scenarios seeing same noise fate per trial) |

---

## Experimental Versions

| Version | What it tests | Key finding |
|---|---|---|
| V1 | Per-call structural noise, original 5 scenarios | Both protocols nearly identical — seed correlation bug + model recovery |
| V2 | Per-session structural noise, 11 scenarios, seed fix | Still similar — structural noise insufficient to expose FP gap |
| V3 | Semantic noise introduction | Mechanism implemented; FP gap expected |
| **V4** | **FP mechanism validation (ε=1.0, 3 scenario groups)** | **Confirm semantic mutations fire correctly before full sweep** |
| **V5** | **Full semantic sweep ε∈{0,0.2,0.4,0.6,0.8,1.0}** | **Primary paper figure: MCP FP≈ε, ACP FP≈0** |
| **V6** | **Mixed noise (structural + semantic)** | **Realistic deployment comparison** |

V4–V6 are currently pending. Run with `run_experiments.py`.

---

## Session FSM

```
INIT → NEGOTIATING → AGREED → EXECUTING ⇄ HOLD
              ↑           ↓
          (reject)    VERIFYING → COMMITTED  ✓
                          ↓
                       EXECUTING ← (retry < limit)
                          ↓
                       ABORTED  ✗  (retry ≥ limit)
```

---

## Available Scenarios

**Dataset-grounded** (deterministic execution oracles):

| Scenario | Source | Oracle | Difficulty |
|---|---|---|---|
| `humaneval_has_close_elements` | HumanEval/0 | Python exec + unit tests | easy |
| `humaneval_sort_third` | HumanEval/33 | Python exec + unit tests | medium |
| `humaneval_fib4` | HumanEval/46 | Python exec + unit tests | medium |
| `humaneval_derivative` | HumanEval/62 | Python exec + unit tests | medium |
| `humaneval_circular_shift` | HumanEval/65 | Python exec + unit tests | medium |
| `spider_concert_hall` | Spider | SQLite execution | medium |
| `spider_student_advisor` | Spider | SQLite execution | medium |
| `spider_employee_manager` | Spider | SQLite execution | hard |
| `spider_department_budget` | Spider | SQLite execution | hard |
| `spider_product_popularity` | Spider | SQLite execution | hard |
| `toolbench_weather_pipeline` | ToolBench | Tool sequence + logic | medium |

**Paper scenarios** (`product_order_json`, `user_profile_fetch`, `data_transform`, + 4 extensions)

**V2 scenarios** (20 domains: infrastructure, data-eng, API, business — see `scenarios/scenarios_v2.py`)
