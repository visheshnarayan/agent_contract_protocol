# Agent Contract Protocol (ACP)

**Reliability Must Be a Protocol-Level Requirement of the Agentic Web**

[Preprint (PDF)](paper/preprint.pdf) · Vishesh Narayan, Faizan Wajid, Ashok Agarwala · University of Maryland

---

## The Problem

Protocols like MCP and A2A treat every agent call as an independent, stateless request. When a tool returns a syntactically valid but semantically wrong result, the protocol passes it through without verification. The agent confidently commits the wrong answer. This is a **false commitment**, and it has nothing to do with model capability.

A more capable model receiving corrupted input produces a *more coherent* but equally wrong answer. The corruption is at the protocol boundary, not in the reasoning.

**MCP false commitment rate under semantic noise — by model family:**

![Cross-model FCR comparison](paper/figures/cross_model_fcr.png)

MCP's false commitment rate (FCR) is 0.27–0.40 regardless of whether you use GPT-4o-mini, Claude Haiku 4.5, or Gemini 2.5 Flash. The gap is structural, not a capability problem.

---

## The Solution

ACP adds a session layer built on three primitives:

1. **Persistent Context Handles** — a shared `SessionID` established at handshake, so session state is protocol-managed, not just accumulated chat history
2. **Structured Error Signaling** — typed `ErrorObject` responses that distinguish semantic failures from transport failures and enable in-session correction without restarting
3. **Deterministic Task Bounds** — `BEGIN_TASK` / `END_TASK` boundaries with an execution oracle that must pass before any output is committed; two and only two terminal states: `COMMITTED` (verified correct) or `ABORTED` (retry limit exceeded)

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

## Results

**ACP achieves FCR = 0.000 across all benchmarks, all noise levels, and all model families.** MCP commits false positives at FCR = 0.27–1.00 depending on task difficulty, even with zero injected noise.

![Multi-dataset headline results](paper/figures/multi_dataset_headline.png)

Evaluated on four published benchmarks: APPS (code generation), InterCode-Spider (multi-turn SQL), SWE-bench Verified (software engineering), TravelPlanner (constrained planning).

**ACP vs. baselines on InterCode-Spider at ε = 0.4:**

![Baseline comparison](paper/figures/baseline_comparison_final.png)

Self-Refine and LLM-as-Judge reduce false positives but cannot eliminate them. Only deterministic oracle verification achieves FCR = 0.000. ACP's typed error feedback yields higher task completion (TCR = 0.900) than MCP + oracle + retry (0.855) because structured error context enables directed self-correction rather than blind retry.

---

## Pipeline Depth

In multi-step workflows an error at step *k* propagates to all downstream steps. Under a stateless protocol with per-step corruption probability ε, the probability of a correct final output is at most (1 − ε)^k. ACP verifies each step before passing output downstream.

![Pipeline yield vs depth](paper/figures/yield_vs_depth.png)

At k = 4 steps, ε = 0.6: **ACP yield = 1.000 vs. MCP yield = 0.100** — a 90-point gap. MCP's error compounds exponentially; ACP's is flat.

ACP's per-session token overhead (5–16×) reverses in total pipeline compute at K ≥ 5 steps for ε = 0.4 and K ≥ 2 steps for ε = 0.8.

![Pipeline cost breakeven](paper/figures/pipeline_breakeven.png)

---

## Setup

Requires Python ≥ 3.11 and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/visheshnarayan/agent_contract_protocol
cd agent_contract_protocol
uv sync
export ANTHROPIC_API_KEY=...
```

```bash
uv run python3 run_tests.py unit                   # protocol unit tests, no API calls (~5s)
uv run python3 run_tests.py integration            # end-to-end, requires API key (~2–5 min)
uv run python3 run_tests.py benchmark --trials 5   # ACP vs. MCP comparison
uv run python3 main.py demo --noise 0.2            # single ACP session demo
```

---

## Repository Structure

```
acp/                    # Core protocol library
  primitives.py         # Contract, ErrorObject, SessionMetrics, FSM states
  fsm.py                # 8-state session FSM with InvalidTransitionError
  ccs.py                # Central Contract Store — externalized session state
  session.py            # ACPSession orchestrator
  agents/               # RequestingAgent, RespondingAgent
  noise/injector.py     # Fault injector: SEMANTIC_CORRUPTION, MISSING_FIELD, SYNTAX_ERROR

baseline/
  mcp_session.py        # Stateless MCP baseline (structural validation only)

scenarios/              # Benchmark scenarios with deterministic execution oracles
experiments/            # Runner, sweep, graphs, token accounting
paper/                  # Preprint PDF + LaTeX source + all figures
```

---

## Citation

```bibtex
@article{narayan2026acp,
  title   = {Reliability Must Be a Protocol-Level Requirement of the Agentic Web},
  author  = {Narayan, Vishesh and Wajid, Faizan and Agarwala, Ashok},
  year    = {2026},
  note    = {Preprint}
}
```
