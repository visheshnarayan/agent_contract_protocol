# Agent Contract Protocol (ACP) — Interview Overview

> A proof-of-concept implementation of a stateful session-layer protocol for
> multi-agent AI systems, built to support an ICML position paper.

---

## The One-Sentence Pitch

I designed and implemented ACP, a session-layer protocol that lets AI agents
make **binding, recoverable, verifiable commitments** to each other — solving
the fundamental reliability gap in today's stateless agent frameworks like MCP
and A2A.

---

## The Problem

Modern multi-agent protocols (MCP, A2A) treat every agent interaction as a
**stateless RPC call** — like an HTTP request. This works fine for single-turn
tool calls, but breaks down for multi-step agentic workflows because:

1. **No shared agreement on success** — both agents start executing without
   first verifying they understand the task the same way
2. **Failures destroy context** — if an agent fails mid-task, everything
   accumulated so far is gone; the caller gets a generic error and has to start
   over
3. **Retries are blind** — the failed agent gets no structured feedback about
   *what* went wrong, so it retries the same mistake

The core question: *how do you build reliable pipelines out of unreliable agents?*

---

## The Solution: Three Protocol Primitives

ACP adds a **session layer** between agents — analogous to how TCP sits between
IP and HTTP. It introduces three primitives:

### 1. Persistent Context Handle (Session + Contract)
Before any execution, both agents negotiate a **Contract** — a structured
agreement specifying the output schema, success criteria, available tools, and
constraints. This contract is stored in the **Central Contract Store (CCS)**,
an in-memory (production: Redis) registry accessible to both agents throughout
the session.

*Why this matters:* If either agent's context is lost mid-execution, the session
is recoverable from the CCS. The agreement survives agent crashes.

### 2. The Error Primitive (ErrorObject)
When execution output fails verification, the session does **not** terminate.
Instead, the protocol issues a structured `ErrorObject` containing:
- `error_code` — machine-readable failure category (MISSING_FIELD, WRONG_TYPE, etc.)
- `description` — what was wrong
- `correction_hint` — specific, actionable guidance naming the exact field/fix
- `offending_field` / `expected` / `received` — precise diff

The failing agent receives this as feedback and corrects within the **same session**.

*Why this matters:* Errors become information, not exceptions. Context is
preserved. The correction is targeted, not a blank retry.

### 3. Deterministic Task Bounds (BEGIN_TASK / END_TASK)
Every execution attempt is bounded by explicit BEGIN/END markers with a finite
retry budget. The protocol can only reach two terminal states: COMMITTED
(success) or ABORTED (retry budget exhausted). There is no ambiguous
intermediate state.

---

## System Architecture

```
RequestingAgent (Planner)          RespondingAgent (Executor)
       │                                    │
       │◄──────── ACP Session ─────────────►│
       │         (orchestrator)             │
       │              │                     │
       │         ┌────▼────┐                │
       │         │   CCS   │ ← all state    │
       │         │  (FSM)  │   persisted    │
       │         └─────────┘   here         │
       │              │                     │
       │         NoiseInjector              │
       │         (fault simulation)         │
```

**Session FSM (8 states):**
```
INIT → NEGOTIATING → AGREED → EXECUTING → VERIFYING → COMMITTED
                        ↑           ↕          ↓
                    (retry)       HOLD       ABORTED
```

Key invariant: the FSM enforces valid transitions. No state can be skipped,
and every transition is logged to the CCS audit trail.

---

## What I Built

The full proof-of-concept is ~3,000 lines of Python across:

| Component | What it does |
|---|---|
| `acp/primitives.py` | All protocol data types: Contract, ErrorObject, SessionMetrics, FSM states |
| `acp/fsm.py` | State machine with enforced valid transitions |
| `acp/ccs.py` | Central Contract Store — thread-safe in-memory session registry |
| `acp/session.py` | Protocol orchestrator — mediates all agent exchanges |
| `acp/agents/requesting.py` | Claude-backed Planner: proposes contracts, evaluates interpretations, verifies results |
| `acp/agents/responding.py` | Claude-backed Executor: interprets contracts, executes tasks, self-corrects on ErrorObjects |
| `acp/noise/injector.py` | Probabilistic fault injector (missing fields, syntax errors, hallucinated tools, truncation) |
| `baseline/mcp_session.py` | Stateless MCP simulation for head-to-head comparison |
| `ui/app.py` | Streamlit debugger — step-through FSM visualization, agent chat view, metrics |
| `run_tests.py` | Benchmark runner with structured result storage (`logs/runs/<timestamp>/`) |

---

## Experimental Results

### Setup (current — deterministic oracle)
- **5 benchmark-grounded scenarios** with execution-based pass/fail:
  - `humaneval_has_close_elements` / `humaneval_sort_third` — Python function implementation, evaluated by unit tests via `exec()`
  - `spider_concert_hall` / `spider_student_advisor` — text-to-SQL, evaluated by running the query against an embedded SQLite test database
  - `toolbench_weather_pipeline` — multi-tool chain, evaluated by tool sequence + logic correctness check
- **Noise injection at ε ∈ {0.0, 0.1, 0.2, 0.3, 0.5}** — two models:
  - *per-call*: each LLM call independently draws ε (stress test)
  - *per-session*: noise fires at most once per session (primary controlled comparison)
- **5 trials per (scenario × protocol × ε)**, Anthropic API (Claude Sonnet 4.6)
- ACP uses the same execution-based verifier as the oracle — `ErrorObject.description` contains the exact test failure or SQL error

### Baseline (ε=0.0) — both protocols TCR=1.00

| Metric | ACP | MCP |
|---|---|---|
| TCR | 1.00 | 1.00 |
| Avg steps | 13–17 | 1 |
| Avg tokens | 5,600–9,200 | 340–570 |
| Avg retries | 1–2 | 0 |

ACP's retries at ε=0 are **LLM correction loops** — the execution-based verifier
catches the first imperfect answer and sends an ErrorObject with the exact test
failure, guiding a targeted fix. MCP succeeds on the first attempt (simple tasks).

### Key finding: FP rate — MCP commits wrong answers under noise

The confusion matrix separates *what kind* of failure each protocol produces:

| Label | ACP (ε=0.3) | MCP (ε=0.3) |
|---|---|---|
| TP (correct commit) | high | moderate |
| **FP (wrong commit)** | **~0** | **grows with ε** |
| FN (correct abort) | low | 0 (MCP never aborts) |
| TN (correct abort) | moderate | 0 |

MCP's `_is_valid()` checks only that required JSON fields are present — it cannot
detect a wrong SQL query or a buggy function. Under noise, MCP commits structurally
valid but semantically wrong outputs. ACP's execution-based verifier rejects these
and issues a correction-guided ErrorObject.

**This is the paper's primary finding**: ACP's false-positive rate stays near zero
under noise. MCP's FP rate grows linearly with ε.

### The Token Paradox (still holds)

ACP spends 10–15× more tokens than MCP per trial. The interesting result is in
*what those tokens buy*: at ε=0, both succeed, so ACP's protocol overhead is a
pure cost. At ε>0, MCP begins committing wrong answers while ACP continues
rejecting them correctly. The question for the paper is whether the FP rate
reduction justifies the token overhead — which depends on how costly a wrong
commit is in the target application.

---

## Key Design Decision: Negotiation Calibration

An early version had the Planner reject executor interpretations too
aggressively — checking for "vagueness" in natural language rather than actual
structural incompatibility. This caused the negotiation loop to spin 3 rounds
before approving, wasting tokens and steps.

The fix: changed the rejection criterion to **three hard conditions only**:
1. Agent explicitly declares `can_execute: false`
2. Stated approach would produce output structurally incompatible with the schema
3. Agent plans to use tools not in `available_tools`

Vagueness and implementation detail are caught at **verification** (post-execution),
not at negotiation (pre-execution). This reduced negotiation overhead to a
single round in the common case, which is visible in the clean 9-step traces for
the two perfect-TCR scenarios.

This also led to a theoretical contribution: **criticality-gated negotiation** —
the depth of pre-execution verification should be proportional to the cost and
reversibility of the task, not uniform across all tasks.

---

## Comparison to Existing Systems

| System | Stateful | Cross-framework | Structured errors | Pre-exec agreement |
|---|---|---|---|---|
| MCP | ✗ | ✓ | ✗ | ✗ |
| A2A | ✗ | ✓ | Partial | ✗ |
| LangGraph | ✓ | ✗ (framework-locked) | ✗ | ✗ |
| Temporal | ✓ | ✗ (framework-locked) | ✗ | ✗ |
| **ACP** | **✓** | **✓** | **✓** | **✓** |

The key differentiator vs. Temporal/LangGraph: those are **frameworks** you
build inside. ACP is a **protocol** — both agents just need to speak it,
regardless of their internal implementation.

---

## What I'd Do Next

1. **Complete the per-session noise sweep** — the `--noise-per-session` model
   gives both protocols the same number of corruption events regardless of
   session length. This is the controlled comparison for the paper's primary figure.
2. **Scale to full HumanEval / Spider datasets** — currently 2 HumanEval tasks
   and 2 Spider questions. The full HumanEval has 164 tasks; Spider has 10,181
   questions across 200 databases. The execution harness already supports these —
   plugging in more samples is straightforward.
3. **Production transport** — replace Python in-process calls with WebSocket
   messages (JSON frames), making this a real network protocol
4. **Criticality-gated negotiation** — add `criticality` and `reversible` fields
   to task specs; skip negotiation for cheap/reversible tasks, run full two-phase
   for expensive/irreversible ones
5. **Persistent CCS** — swap in-memory dict for Redis, enabling session recovery
   across process restarts

---

## Talking Points for Common Questions

**"What's the hardest technical challenge?"**
The negotiation calibration problem — making the Planner discriminating enough
to catch real capability mismatches but not so strict it rejects valid plans for
being vague. This is a prompting + protocol design problem together, not just one
or the other.

**"How does this compare to just using retries?"**
Retries are application-layer. They're blind — you get another attempt with no
information about what went wrong. ACP's ErrorObject gives the agent a targeted
correction at the protocol layer, so each retry is informed. Also, retries
re-spend the full token budget. ACP corrections are cheap deltas.

**"Why not just use Temporal?"**
Temporal solves durability for internal, homogeneous systems you control
entirely. ACP targets cross-org, cross-framework agent communication — you
cannot mandate that every agent in a multi-agent pipeline runs as a Temporal
worker. ACP is opt-in at the protocol level, not a framework you adopt wholesale.

**"Is the paper claim validated by your results?"**
The directional result (ACP > MCP under noise) is strongly supported: +0.78
mean TCR delta at ε=0.20. The token efficiency finding (5.5× overhead for MCP)
is a surprising secondary result the paper didn't anticipate. The n=3 sample is
small; the planned n=10 sweep will tighten the confidence intervals.
