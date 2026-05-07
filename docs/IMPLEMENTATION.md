# ACP Implementation — Agent Contract Protocol

> Proof-of-concept implementation for the ICML position paper
> **"Position: Reliability Is a Necessary Requirement for the Agentic Web"**

---

## Overview

This codebase implements the **Agent Contract Protocol (ACP)** — a stateful session-layer protocol for multi-agent systems. The core argument of the paper is that current protocols (MCP, A2A) treat agent interactions as stateless HTTP fire-and-forget requests, which is a fundamental mismatch for multi-turn agentic workflows where a single failure drops all accumulated context.

ACP addresses this by introducing a **Session Layer** (analogous to OSI Layer 5 / TCP for agents) that provides:

1. **Persistent Context Handles** — a `SessionID` with a Central Contract Store (CCS) that survives agent context loss
2. **The Error Primitive** — structured `ErrorObject` responses that keep the session alive on failure instead of returning HTTP 400/500
3. **Deterministic Task Bounds** — explicit `BEGIN_TASK` / `END_TASK` signals with bounded retry limits

---

## Repository Structure

```
acp_implementation/
│
├── acp/                          # Core ACP protocol library
│   ├── primitives.py             # All enums, state types, and data models
│   │                             #   — SessionMetrics, Contract, ErrorObject, FSM states
│   │                             #   — last_attempted_output for FN measurement
│   ├── fsm.py                    # Session lifecycle FSM (Figure 3 of paper)
│   ├── ccs.py                    # Central Contract Store (in-memory session registry)
│   ├── session.py                # ACPSession — stateful proxy orchestrator
│   │                             #   — session_verifier param: replaces LLM Stage 2
│   │                             #   — saves last_attempted_output on every attempt
│   ├── agents/
│   │   ├── base.py               # BaseAgent (shared API plumbing, per-label token tracking)
│   │   ├── requesting.py         # RequestingAgent (Planner/Caller)
│   │   │                         #   — verify_result() accepts semantic_fn for deterministic oracle
│   │   │                         #   — success_criteria = constraints only (not goal text)
│   │   └── responding.py         # RespondingAgent (Executor, session history as CCS proxy)
│   └── noise/
│       └── injector.py           # NoiseInjector (fault simulation)
│                                 #   — per_session=True: cap at one corruption per session
│
├── baseline/
│   └── mcp_session.py            # Stateless MCP simulation (fire-and-forget baseline)
│                                 #   — _extract_json() symmetric with ACP (always on)
│                                 #   — last_attempted_output for FN/FP measurement
│
├── scenarios/
│   ├── __init__.py               # ALL_SCENARIOS registry (name → spec dict)
│   ├── dataset_scenarios.py      # 5 deterministic benchmark scenarios (primary)
│   │                             #   — spider_concert_hall, spider_student_advisor
│   │                             #   — humaneval_has_close_elements, humaneval_sort_third
│   │                             #   — toolbench_weather_pipeline
│   │                             #   — each has session_verifier + ground_truth_evaluator
│   ├── scenario_a.py             # Product Order JSON (legacy, LLM-judged)
│   ├── scenario_b.py             # User Profile Fetch (legacy)
│   └── scenario_c.py             # Data Transform (legacy)
│
├── run_tests.py                  # Unified benchmark runner
│                                 #   — unit / integration / benchmark / all modes
│                                 #   — TrialRecord with confusion matrix (TP/FP/FN/TN)
│                                 #   — results_agg.csv + results_trials.csv per run
│                                 #   — --noise-per-session flag (per-session noise model)
│
├── analyze_runs.py               # Post-run aggregation and plotting
│                                 #   — --label-prefix to glob runs by name
│                                 #   — resilience_curves.png, confusion_breakdown.png
│                                 #   — fp_rate.png, token_efficiency.png, precision_recall.png
│                                 #   — aggregated.csv + report.md
│
├── logs/
│   ├── runs/<timestamp>_<label>/ # One directory per benchmark run
│   │   ├── params.json           # All parameters used
│   │   ├── results.json          # Aggregated data (JSON)
│   │   ├── results_agg.csv       # Per-(scenario, protocol) aggregate metrics
│   │   ├── results_trials.csv    # Per-trial rows with confusion labels
│   │   └── summary.md            # Formatted markdown table
│   ├── analysis/<timestamp>/     # analyze_runs.py output directories
│   └── index.md                  # One-line per run index
│
└── pyproject.toml                # uv project file (matplotlib, seaborn, numpy included)
```

---

## Key Enums and States

### `SessionState` — The FSM (Figure 3)

```
INIT → NEGOTIATING → AGREED → EXECUTING ⇄ HOLD
                  ↑              ↓
              (reject)       VERIFYING → COMMITTED  ✓
                              ↓               ↓
                           EXECUTING ←── (retry < limit)
                              ↓
                           ABORTED  ✗   (retry ≥ limit)
```

| State | Color (paper) | Description |
|---|---|---|
| `INIT` | Blue | Session created, handshake in progress |
| `NEGOTIATING` | Orange | Contract under review / renegotiation loop |
| `AGREED` | Orange | Both agents have accepted the contract |
| `EXECUTING` | Green | RespondingAgent running the task |
| `HOLD` | Green | Long-running work in progress (liveness signal) |
| `VERIFYING` | Green | RequestingAgent validating the result |
| `COMMITTED` | Terminal ✓ | Contract satisfied — session closes successfully |
| `ABORTED` | Terminal ✗ | Retry limit exceeded or explicit abort |

### `MessageType` — The Wire Vocabulary

| Category | Messages |
|---|---|
| Handshake | `HELLO` |
| Contract lifecycle | `CONTRACT`, `INTERPRET`, `APPROVE`, `REJECT`, `CONTRACT_REV` |
| Task lifecycle | `BEGIN_TASK`, `END_TASK`, `HOLD`, `RESUME` |
| Execution | `RESULT`, `VERIFY` |
| Error (core primitive) | `ERROR` |
| Terminal | `COMMIT`, `ABORT` |

### `ErrorCode` — Structured Error Taxonomy

| Code | Triggered By |
|---|---|
| `SCHEMA_VIOLATION` | Output doesn't match declared schema |
| `MISSING_FIELD` | Required field absent from output |
| `WRONG_TYPE` | Field present but wrong data type |
| `HALLUCINATED_TOOL` | Agent invoked a tool that doesn't exist |
| `INVALID_TOOL_CALL` | Tool call syntax malformed |
| `SYNTAX_ERROR` | Response is not valid JSON |
| `SEMANTIC_ERROR` | Syntactically valid but semantically wrong |
| `PLAN_TOO_VAGUE` | Interpretation missing required specifics |
| `CAPABILITY_MISMATCH` | Agent cannot satisfy the contract |
| `VERIFICATION_FAILED` | Output failed `success_criteria` |
| `RETRY_LIMIT_EXCEEDED` | Session must be aborted |

### `NoiseType` — Fault Injection (Experiments)

| Type | Effect |
|---|---|
| `MISSING_FIELD` | Drop a required JSON field |
| `SYNTAX_ERROR` | Corrupt JSON brackets / quotes |
| `HALLUCINATED_TOOL` | Replace tool name with invented one (e.g., `get_usr_data`) |
| `TRUNCATED_OUTPUT` | Cut response string mid-way |
| `WRONG_TYPE` | Change a field value to the wrong type |

---

## Component Deep Dives

### `acp/primitives.py` — Data Models

**`Contract`** — The shared task specification anchoring a session:
```python
Contract(
    task_description = "Generate a valid product order JSON...",
    output_schema    = {"product_id": "string", "quantity": "int", ...},
    success_criteria = "All fields present, quantity > 0, ...",
    available_tools  = ["json_validator"],
    constraints      = ["quantity must be positive"],
    revision         = 0,          # increments on each CONTRACT_REV
)
```

**`ErrorObject`** — The core ACP error primitive (Section 4.2):
```python
ErrorObject(
    error_code       = ErrorCode.MISSING_FIELD,
    description      = "Required field 'quantity' absent from output",
    correction_hint  = "Include quantity as a positive integer",
    offending_field  = "quantity",
    expected         = "integer > 0",
    received         = None,
    session_id       = "2e2fca85",
)
```
> **Key property**: the session stays **ALIVE** when an `ErrorObject` is issued. The `RespondingAgent` receives it as feedback and self-corrects within the same session — no restart, no lost context.

**`Interpretation`** — Two-phase contract acknowledgment (Section 4.4):
```python
Interpretation(
    can_execute              = True,           # (a) Boolean capability check
    understanding            = "I will...",    # (b) Semantic interpretation text
    planned_approach         = "Step 1: ...",
    clarifications_needed    = [],
)
```

**`SessionMetrics`** — Maps to Table 1 of the paper:

| Field | Paper Column |
|---|---|
| `steps` | Avg. Steps |
| `retries` | Avg. Retries |
| `error_objects_issued` | Err. Objects |
| `tokens` | Tokens |
| `success` → TCR | TCR ↑ |

---

### `acp/fsm.py` — Finite State Machine

Enforces Figure 3 via an explicit `VALID_TRANSITIONS` set. Attempting an illegal transition raises `InvalidTransitionError` — the protocol converts this to an `ErrorObject` rather than crashing the session.

```python
VALID_TRANSITIONS = {
    (INIT,        NEGOTIATING),   # HELLO accepted
    (NEGOTIATING, NEGOTIATING),   # renegotiation loop (on REJECT)
    (NEGOTIATING, AGREED),        # APPROVE
    (AGREED,      EXECUTING),     # BEGIN_TASK
    (EXECUTING,   HOLD),          # liveness signal
    (HOLD,        EXECUTING),     # RESUME
    (EXECUTING,   VERIFYING),     # END_TASK received
    (VERIFYING,   COMMITTED),     # verification PASS
    (VERIFYING,   EXECUTING),     # verification FAIL, retry < limit
    (VERIFYING,   ABORTED),       # retry >= limit
    # ABORT from any non-terminal state
    ...
}
```

---

### `acp/ccs.py` — Central Contract Store

Thread-safe in-memory store. Maintains per-session:

- `current_contract` — the active (possibly revised) Contract
- `revisions` — full history of every `ContractRevision`
- `state` — current `SessionState`
- `error_log` — every `ErrorObject` issued
- `execution_cache` — intermediate reasoning artifacts
- `audit_trail` — immutable `AuditEntry` list of all events
- `retry_count` / `negotiation_rounds` — enforcement counters

This externalized state is what allows sessions to survive individual agent context loss — the CCS never forgets.

---

### `acp/session.py` — ACPSession (The Stateful Proxy)

The main orchestrator. Runs the complete lifecycle:

```
run()
 ├─ HELLO handshake → NEGOTIATING
 ├─ propose_contract()
 ├─ _run_negotiation()          # NEGOTIATING loop until AGREED or abort
 │    ├─ interpret_contract()   # RespondingAgent two-phase ack
 │    ├─ evaluate_interpretation() # RequestingAgent validates
 │    └─ [REJECT → CONTRACT_REV → loop] or [APPROVE → AGREED]
 └─ _run_execution_loop()       # EXECUTING → VERIFYING loop
      ├─ execute() or correct()
      ├─ NoiseInjector.maybe_corrupt()   # fault simulation
      ├─ verify_result()
      └─ [PASS → COMMIT] or [FAIL → ErrorObject → CONTRACT_REV → retry]
```

**Key invariant**: failures issue `ErrorObject` and loop — they never terminate the session prematurely.

---

### Agents — Claude-Backed

Both agents use **`claude-sonnet-4-6`** at `temperature=0.3`.

**`RequestingAgent`** (Planner/Caller):
- `propose_contract(task_spec)` → `Contract`
- `evaluate_interpretation(contract, interp)` → `(approved, reason, error?)`
- `verify_result(contract, raw_output)` → `(passed, error?)`
- `propose_contract_revision(contract, error)` → `Contract` (rev+1)

**`RespondingAgent`** (Executor):
- `interpret_contract(contract)` → `Interpretation`
- `execute(contract)` → `ExecutionResult`
- `correct(contract, error, previous_output)` → `ExecutionResult`

The `correct()` method is the self-correction loop — it receives the `ErrorObject` as a formatted feedback block and fixes only the identified issue, preserving everything else from the previous attempt.

---

### `baseline/mcp_session.py` — The Stateless Baseline

Simulates Algorithm 1 from the paper:

```
execute()
  → if invalid: AttemptRepair() (rule-based: fix brackets, extract JSON)
  → retry up to N times
  → if still failing: invoke helper agent (second LLM call)
```

Key differences from ACP:
- No session state — each retry reconstructs context from scratch
- No `ErrorObject` — failure is a boolean flag
- No contract negotiation — no mutual understanding phase
- No CCS — accumulated context is lost on failure
- Recovery complexity is application-layer, not protocol-layer

---

## Test Scenarios

### Scenario A — Product Order JSON (`scenario_a.py`)
Mirrors **Appendix A** of the paper (Session `2e2fca85`).

- **Negotiation failure**: initial plan rejected as "too vague" → `PLAN_TOO_VAGUE` → contract revision forces explicit validation logic
- **Execution failure**: `quantity` and `price_usd` missing from first attempt → `MISSING_FIELD` → contract revised with explicit types → correct output on attempt 2

Required fields: `product_id`, `quantity`, `price_usd`, `customer_name`, `order_timestamp`, `validation_status`

### Scenario B — User Profile Fetch (`scenario_b.py`)
Mirrors **Appendix B** of the paper (Session `4f1g92b6`).

- **Hallucinated tool**: agent calls `get_usr_data` instead of `fetch_user_profile` → `HALLUCINATED_TOOL` → contract revised with correct tool schema
- **Syntax noise**: second attempt corrupted by noise → `SYNTAX_ERROR` → contract tightened with strict JSON formatting requirement
- Final attempt succeeds

Available tool: `fetch_user_profile` (only this; noise injector replaces it with invented names)

### Scenario C — Data Transform (`scenario_c.py`)
Original scenario, stresses the `VERIFYING` phase.

- Requires computed fields: `total_value = subtotal - discount + tax_amount`
- Uses multiple tools: `compute_tax`, `generate_uuid`, `validate_schema`
- Semantic validation: computed fields must be mathematically consistent
- Nested `items` array with per-item schema requirements

---

## Experiment Runner

Replicates **Table 1** of the paper:

```
Noise (ε) | Protocol | TCR↑ | Avg Steps | Avg Retries | Err Objects | Tokens
──────────┼──────────┼──────┼───────────┼─────────────┼─────────────┼───────
0.0       | ACP      | 0.60 |       7.0 |         3.0 |         1.2 | 1216.6
          | MCP      | 0.80 |       2.0 |         0.0 |         0.0 |  274.0
0.1       | ACP      | 0.80 |       7.2 |         3.2 |         1.4 | 1513.2
          | MCP      | 0.40 |       2.0 |         0.0 |         0.0 |  276.8
0.2       | ACP      | 0.80 |       7.8 |         3.8 |         1.6 | 1434.8
          | MCP      | 0.60 |       2.0 |         0.0 |         0.0 |  244.8
```

The efficiency-reliability trade-off:
- Under **zero noise**, MCP wins on TCR (no overhead) — the paper's "Strictness Tax"
- Under **noise (ε ≥ 0.1)**, ACP's TCR stays robust; MCP's collapses
- ACP's higher token/step count is **deterministic recovery overhead**, not waste

---

## Running the Implementation

### Setup

```bash
export ANTHROPIC_API_KEY=sk-ant-...
uv sync
```

### Demo — Single ACP session (full lifecycle trace)

```bash
uv run python main.py demo --noise 0.2
```

Shows: `HELLO → NEGOTIATING → AGREED → EXECUTING → VERIFYING → COMMITTED`
With CCS audit trail printed at the end.

### Single Scenario

```bash
uv run python main.py scenario --name user_profile_fetch --noise 0.2 --trials 3
uv run python main.py scenario --name product_order_json --noise 0.1 --trials 5
uv run python main.py scenario --name data_transform --noise 0.0 --trials 3
```

### Full Comparison (Table 1 replication)

```bash
uv run python main.py compare --trials 5
```

Runs all 3 scenarios × 3 noise rates × 5 trials × 2 protocols = 90 sessions.
Outputs the comparison table and exports `results.csv`.

---

## Design Decisions

| Decision | Rationale |
|---|---|
| In-memory CCS | Sufficient for PoC; production would use Redis/Postgres |
| `claude-sonnet-4-6` for both agents | Consistent capability; haiku is cheaper but less reliable for strict schema adherence |
| `temperature=0.3` | Slight determinism without eliminating correction capability |
| Noise injected after `execute()`, before `verify_result()` | Accurately simulates the protocol boundary where hallucinations manifest |
| `max_retries=3` default | Matches the paper's observed ~3.x average retries at noise ε=0.2 |
| Rule-based repair in MCP baseline | Intentionally limited — represents realistic application-layer error handling, not a strawman |
| `correct()` receives `previous_output` | Lets the agent fix only the identified issue rather than regenerating from scratch |
