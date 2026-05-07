# ACP — Deep Dive: Problem Space, Prior Art, Limitations, and Evolution

> This document is a research-level analysis of what ACP solves, what already
> exists in the space, where ACP falls short, and how the design evolves toward
> a more general and adoptable form.

---

## 1. The Actual Problem (Stated Precisely)

The paper frames ACP as "the missing session layer." That is a mechanism
description. The underlying problem is more fundamental:

> **Agents have no way to make binding, recoverable, verifiable commitments
> to each other. When a failure occurs, accumulated intent is lost because
> it was never persisted anywhere both parties could access.**

Current protocols treat every agent interaction as a stateless RPC call. This
is the right design for single-turn tool use — call `fetch_url`, get a result,
done. It is the wrong design for multi-turn agentic workflows where:

- Both agents must agree on what "done" means before starting
- Partial progress has value and should not be discarded on failure
- Failures should produce structured, actionable feedback — not exceptions
- The record of what was agreed and attempted should outlive any individual agent

The word **commitment** is key. When Agent A sends a task to Agent B:

- Under MCP/A2A: B receives a request. There is no binding agreement. B will
  try. If B fails at step 4, A has no idea what happened at steps 1-3. Nothing
  was committed to anywhere.
- Under ACP: B and A negotiate a contract. Both sign off. The contract and all
  execution history live in the CCS. If B fails at step 4, A reads the CCS and
  knows exactly where things broke and what was last attempted.

**The session is the implementation. Persistent, verifiable, recoverable intent
is the value.**

---

## 2. Prior Art — What Already Exists

### 2.1 Temporal / Durable Execution

**What it does:** Persists every state transition to an append-only event log.
Workflows can be replayed from any checkpoint. If an agent crashes mid-workflow,
Temporal reruns from the last durable state.

**Overlap with ACP:** Functionally very similar to ACP's CCS. Temporal's event
history is the audit trail. Workflow replay is analogous to the
`correct()` → retry loop.

**Where it differs:**
- Temporal is a **framework** you build your entire system inside. Both agents
  must be running Temporal workers. You cannot interop with an external agent
  that isn't Temporal-aware.
- Temporal ensures workflows *complete* but says nothing about whether both
  parties *understood the task the same way* before starting. There is no
  analogue to ACP's contract negotiation.
- Temporal's failure handling is code-level (activity retries, saga
  compensation). ACP's is protocol-level (ErrorObjects with structured
  correction hints the agent receives as feedback).

**Verdict:** Temporal solves the durability problem for homogeneous internal
systems. ACP targets heterogeneous, cross-org, cross-framework agent
communication where you cannot mandate a shared runtime.

---

### 2.2 LangGraph Checkpointing

**What it does:** Graph-based agent orchestration with a persistent checkpoint
store (SQLite, Redis, Postgres). Graph state is saved between steps; agents can
resume from checkpoints.

**Overlap with ACP:** The checkpoint store is a local CCS analogue. The graph
structure implicitly encodes some notion of task decomposition.

**Where it differs:**
- Framework-level, not protocol-level. Both agents must be LangGraph nodes.
- No contract negotiation. The graph topology is defined by the developer, not
  negotiated between agents at runtime.
- No structured error primitive. Node failures propagate as Python exceptions
  or conditional edge routing — not typed feedback frames.
- No cross-org interoperability.

**Verdict:** Right tool for teams building homogeneous LangGraph systems.
Leaves the cross-boundary reliability problem completely unsolved.

---

### 2.3 Google A2A (Agent-to-Agent Protocol, 2025)

**What it does:** Explicitly designed for agent-to-agent communication. Defines
a task lifecycle with states (`submitted`, `working`, `completed`, `failed`).
Uses HTTP + SSE. Supports streaming and push notifications.

**Overlap with ACP:** Task lifecycle states map closely onto ACP's FSM.
A2A's `TaskStatus` objects are analogous to ACP's session state transitions.

**Where it differs:**
- No structured error primitive. Failure is a terminal `failed` state. There
  is no analogue to ACP's `ErrorObject` — recovery is application-layer, not
  protocol-layer.
- No contract negotiation. A2A assumes the called agent can handle the request;
  there is no two-phase acknowledgment verifying mutual understanding.
- No explicit retry bounds or correction loops. The calling agent must implement
  its own retry logic.
- Stateless between tasks. A2A does not persist cross-task context.

**Verdict:** A2A is a well-engineered stateless task protocol. It is the right
successor to MCP for multi-agent routing. It does not solve the reliability
problem for multi-turn workflows — and it was probably not designed to.

---

### 2.4 FIPA-ACL (Foundation for Intelligent Physical Agents, 1990s)

**What it does:** A full agent communication language based on speech act theory
(Austin, Searle). Defines performatives — typed speech acts that carry
commitments. Core performatives: `inform`, `request`, `agree`, `refuse`,
`failure`, `not-understood`, `propose`, `accept-proposal`, `reject-proposal`.
Also defines interaction protocols (contract net, auction, etc.).

**Overlap with ACP:** The overlap is substantial and should be acknowledged in
the paper. ACP's `MessageType` vocabulary (`CONTRACT`, `APPROVE`, `REJECT`,
`ERROR`, `COMMIT`) maps almost directly onto FIPA-ACL performatives. The
two-phase contract negotiation is a direct instance of FIPA's contract net
protocol. The ErrorObject is a structured `failure` performative.

**Where FIPA failed:**
- The 90s multi-agent systems community was too academic. No major platform
  adopted FIPA before the web consolidated around HTTP.
- FIPA-ACL required XML serialization over custom transports at a time when
  JSON and REST did not exist. The tooling overhead was prohibitive.
- No LLM-backed agents existed, so the semantic interpretation problem was
  intractable. You could not ask an agent to *understand* a task description —
  you had to formally specify everything.

**Why ACP is different from FIPA in 2026:**
- LLMs make semantic contract interpretation tractable. The `interpret_contract`
  step works because the RespondingAgent can actually understand natural language
  task descriptions.
- JSON over WebSocket is the FIPA transport problem solved.
- The commitment semantics FIPA got right 30 years ago are now implementable.

**Verdict:** ACP is FIPA-ACL made tractable by LLMs and modern tooling. The
paper must cite FIPA and explain why now is different. Failure to do so is the
most likely reviewer objection.

---

### 2.5 Saga Pattern (Distributed Systems)

**What it does:** Handles long-running distributed transactions by defining
compensating transactions for each step. If step 4 fails, the saga executes
compensating actions for steps 1-3 to restore consistency.

**Overlap with ACP:** ACP's `ABORT` + audit trail is structurally similar to a
saga log. The CCS is the saga coordinator.

**Where it differs:**
- Sagas are about *consistency restoration*, not *task continuation*. A saga
  undoes what was done. ACP keeps the session alive and tries to complete
  the task through structured self-correction.
- Sagas assume deterministic compensating actions. LLM-backed agents produce
  non-deterministic outputs; there is no reliable compensating action for
  "the model hallucinated."
- No semantic contract or mutual understanding phase.

**Verdict:** Sagas solve the distributed consistency problem. ACP solves the
semantic reliability problem. They address different failure modes.

---

### 2.6 OpenAI Assistants API (Threads)

**What it does:** A `thread_id` persists conversation history across API calls.
Tool results are injected into the thread context. The thread is a persistent,
centralized context store.

**Overlap with ACP:** The thread is a centralized CCS. The `run` lifecycle
(queued → in_progress → completed / failed / requires_action) is an FSM.

**Where it differs:**
- Proprietary and centralized in OpenAI's infrastructure.
- No contract negotiation. No structured error primitive. No cross-agent sessions.
- A thread is a conversation, not a commitment. There is no schema, no success
  criteria, no structured error handling.

**Verdict:** A good user-facing UX feature. Not a protocol.

---

## 3. What ACP Gets Right

### 3.1 The Error Primitive

The most genuinely novel design choice. Instead of failure terminating the
session (HTTP 4xx/5xx), failure produces a typed `ErrorObject` that keeps the
session alive. The agent receives structured, actionable feedback and
self-corrects within the same session context.

No existing protocol does this. MCP, A2A, HTTP, and gRPC all treat errors as
terminal. The application layer must handle recovery — which means every
developer reimplements the same retry/correction logic.

Making error handling a protocol primitive means:
- Any two ACP-speaking agents get error recovery for free
- The structure of errors is standardized (error code, description, correction
  hint, offending field) — not ad-hoc strings
- The audit trail records every ErrorObject, making failure analysis systematic

### 3.2 Two-Phase Contract Negotiation

The `INTERPRET → APPROVE/REJECT` handshake verifies semantic alignment before
execution starts. This is qualitatively different from what any other protocol
does. MCP, A2A, and HTTP assume the called agent can handle the request. ACP
verifies that the agent *understands* the task the same way the caller does.

This catches a class of failures that no amount of retry logic can fix: the
agent thought it was being asked for X and produced X, but the caller wanted Y.
Under stateless protocols, this requires a full restart with a clarified prompt.
Under ACP, it is caught in negotiation and addressed via `CONTRACT_REV` before
any execution tokens are spent.

### 3.3 Deterministic Task Bounds

Explicit `BEGIN_TASK` / `END_TASK` signals with bounded retry limits mean both
agents always know what phase the session is in. There is no ambiguity about
whether a task is running, complete, or failed. This makes the protocol
formally analyzable — you can prove the session terminates (in at most
`max_retries` steps) without needing to model agent internals.

---

## 4. Limitations of ACP As Designed

### 4.1 Bilateral Only

The current design is one `RequestingAgent` ↔ one `RespondingAgent`. Real
agentic workflows are graphs: orchestrators, subagents, verifier-agents,
tool-agents. ACP has no model for:
- One requesting agent coordinating multiple responding agents in parallel
- A responding agent that itself becomes a requesting agent for a sub-task
- Shared sessions across more than two parties

This is the most significant structural limitation. Every real production
workflow that goes beyond a single API call will encounter this.

### 4.2 The Strictness Tax

ACP's own experimental results (Table 1) show MCP outperforms ACP on TCR at
ε=0.0 (no noise). The negotiation overhead actively hurts when nothing is going
wrong. This creates a calibration problem: the developer must predict whether
their workflow will encounter failures before choosing the protocol. If they
predict wrong, they pay the overhead for nothing.

### 4.3 Adoption Requires Both Sides

For ACP to work, both the requesting agent and the responding agent must
implement the protocol. Unlike TLS (which wraps any transport transparently),
ACP requires both parties to understand contracts, interpret them, and speak
the ACP message vocabulary. In a heterogeneous ecosystem where agents are built
by different teams using different frameworks, this coordination cost is high.

### 4.4 LLM Non-Determinism Is Not Fully Addressable

ACP handles structured failures well (missing fields, wrong types, syntax
errors). It handles semantic failures poorly. If the model produces output
that is syntactically correct and passes the LLM verifier but is factually
wrong, ACP has no mechanism to catch this. The reliability guarantee is only
as strong as the verification step — which is itself an LLM call.

### 4.5 No Trust / Capability Attestation

The `INTERPRET` phase verifies *semantic understanding* (does the agent say it
understands the task?) but not *capability* (can the agent actually do it?).
A misconfigured or malicious agent can always return `can_execute: true`. The
contract is a handshake, not a credential.

### 4.6 No Multi-Org Incentive Alignment

In cross-org deployments, why would Agent B comply with an ACP contract if
compliance is expensive? ACP's only enforcement is session abort — a mild
consequence. Real commitment protocols (legal contracts, smart contracts) have
enforcement mechanisms. ACP has structured error messages.

---

## 5. The Evolution: Toward a More General Design

### 5.1 Reframe: From Session Protocol to Commitment Protocol

**Current framing:** ACP is the missing session layer (OSI Layer 5) for agents.

**Refined framing:**
> ACP is a commitment protocol that makes agent intent persistent, verifiable,
> and recoverable across failures — regardless of the underlying communication
> protocol.

This reframe does several things:

- **Survives the Temporal objection.** "Just use Temporal" solves durability
  but not semantic commitment. Two agents can use Temporal and still have no
  shared definition of success, no structured error vocabulary, and no mutual
  understanding phase.
- **Connects to a richer literature.** Commitment protocols are well-studied in
  distributed systems, game theory, and formal verification. This framing lets
  the paper draw on that work rather than reinventing it.
- **Makes the ErrorObject a natural consequence.** If the protocol is about
  commitments, then a failure is a *breach of commitment* — and the ErrorObject
  is the structured breach notification that initiates remediation. This is much
  more intuitive than "error primitive."

---

### 5.2 Directed Intent Graphs (Generalization to Multi-Agent)

The bilateral session generalizes to a **directed graph of intent** that
multiple agents can read, write, and commit to.

```
Intent Graph for: "Produce quarterly report"

[Goal Node]  "Produce Q4 report"
      │
      ├──→ [SubIntent]  "Fetch revenue data"
      │         Contract: {schema: {...}, criteria: "..."}
      │         Assigned: Agent A
      │         State: COMMITTED ✓
      │         Output: {revenue: 4.2M, ...}
      │
      ├──→ [SubIntent]  "Fetch cost data"
      │         Contract: {schema: {...}, criteria: "..."}
      │         Assigned: Agent B
      │         State: EXECUTING
      │         Error log: [MISSING_FIELD @ attempt 1]
      │
      └──→ [SubIntent]  "Generate narrative"
                Contract: {schema: {...}, criteria: "..."}
                Assigned: Agent C
                State: WAITING
                Depends on: [revenue node, cost node]
```

Each node is an ACP-style contract with a commitment state. The graph is the
generalized CCS. Key properties:

**Failure recovery without restart.** If Agent B fails while fetching cost
data, any capable agent can read the node (contract, current state, error log,
last output) and continue from where B left off. Intent persists regardless of
which agent is executing it.

**Parallelism.** Revenue fetch and cost fetch are independent nodes — they
execute concurrently. The narrative node has a dependency edge and waits.
This is not expressible in ACP's bilateral session model.

**Composability.** Any SubIntent node can itself be the root of a sub-graph.
Agent A's "fetch revenue" task might decompose into database queries, API
calls, and transformations — each its own committed node with its own
contract.

**Cross-org auditability.** The intent graph is readable by any party with
access (orchestrator, auditor, regulator). No single agent owns the truth.

**Implementation path:** The current ACP CCS is the degenerate case of a
directed intent graph with exactly two nodes (requesting and responding) and
one edge. Generalizing requires:
- A graph data structure replacing the flat session record
- Dependency resolution (when can a node begin executing?)
- Node-level FSM (each node has its own INIT→COMMITTED lifecycle)
- Assignment protocol (which agent picks up which node?)

The SQLite-backed agent-local CCS maps naturally: each agent stores the nodes
it owns. Shared nodes (multi-agent handoffs) require the notary/witness model
from `PROTOCOL_DESIGN.md`.

---

### 5.3 ACP as a Reliability Wrapper (Not a Replacement Protocol)

The highest-leverage architectural decision for adoption:

> **ACP should be a reliability layer that wraps existing protocols, not a
> replacement for them.**

This is analogous to TLS: TLS does not replace TCP, it wraps any transport and
adds confidentiality/integrity as a protocol property. ACP would add **semantic
reliability** to any transport that lacks it.

```
┌─────────────────────────────────────────────────────────────┐
│                    APPLICATION LAYER                         │
│              Your agent code (any framework)                 │
└──────────────────────────┬──────────────────────────────────┘
                           │
┌──────────────────────────▼──────────────────────────────────┐
│                    ACP WRAPPER LAYER                         │
│  - Contract negotiation                                      │
│  - ErrorObject generation and routing                        │
│  - CCS (agent-local SQLite or shared graph)                  │
│  - FSM enforcement (valid transitions only)                  │
│  - Audit trail                                               │
└──────────────────────────┬──────────────────────────────────┘
                           │
          ┌────────────────┼────────────────┐
          ▼                ▼                ▼
      ACP-over-MCP   ACP-over-A2A   ACP-over-HTTP
   (wraps MCP tool  (adds errors   (raw HTTP APIs)
    calls in        to A2A tasks)
    sessions)
```

**ACP-over-MCP:** The MCP server is unchanged. The calling side wraps each
multi-step MCP workflow in an ACP session. Contracts are negotiated before the
first tool call. ErrorObjects are generated when tool results fail validation.
The session persists across multiple MCP calls. From the MCP server's
perspective, it receives normal tool calls. The reliability layer is entirely
on the calling side.

**ACP-over-A2A:** A2A handles task routing and streaming. ACP adds two-phase
contract negotiation before A2A task submission, and wraps A2A's `failed`
terminal state into a recoverable ACP `ErrorObject` + retry loop.

**ACP-over-HTTP:** For agents that expose raw HTTP APIs. ACP acts as a
stateful session wrapper around what would otherwise be stateless REST calls.

**Why this matters for adoption:** Instead of requiring ecosystem-wide adoption
of a new protocol, a single team can add ACP reliability to their existing MCP
or HTTP agent workflows without changing any downstream services. Adoption
starts at one side of the communication, not both.

---

### 5.4 Capability Attestation (Addressing the Trust Gap)

The `INTERPRET` phase currently verifies semantic understanding via LLM
self-report: the agent says `can_execute: true`. This is not a capability proof.

A stronger version: **signed capability credentials.**

```json
{
  "agent_id": "agent-b-executor",
  "capability": "fetch_user_profile",
  "attestation": {
    "issuer": "capability-registry.example.com",
    "successful_executions": 1247,
    "last_verified": "2026-03-01T00:00:00Z",
    "signature": "sha256:abc123..."
  }
}
```

The requesting agent verifies the credential before `APPROVE`. A capability
registry (could be a simple HTTP service) issues credentials based on observed
execution history. This does not require blockchain — a signed JWT from a
trusted registry is sufficient for most cases.

This closes the gap between "the agent says it can do this" and "there is
evidence the agent has done this reliably."

---

### 5.5 Contract Language Expressiveness

Current contracts are flat: a single output schema, a single success criteria
string. Real tasks are hierarchical and context-dependent.

A more expressive contract language would support:

**Conditional schemas:** The output schema depends on intermediate values.
```json
{
  "output_schema": {
    "if": {"field": "order_type", "equals": "international"},
    "then": {"required": ["tax_id", "customs_code"]},
    "else": {"required": ["zip_code"]}
  }
}
```

**Hierarchical success criteria:** Success at the top level depends on
sub-task completion.
```json
{
  "success_criteria": {
    "all_of": [
      "revenue_data.total > 0",
      "cost_data.categories.length >= 3",
      "narrative.word_count between 500 and 1000"
    ]
  }
}
```

**Tool invocation verification:** Not just "use only these tools" but "you
must call `compute_tax` with these argument constraints."

This connects to formal verification research (pre/post conditions, Hoare
logic) — the contract becomes a partial specification of the agent's behavior
that can be mechanically checked.

---

## 6. Positioning Map

```
                    FRAMEWORK-LEVEL
                          │
              Temporal ───┼─── LangGraph
              (durable)   │    (checkpoints)
                          │
   ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─
   STATELESS              │              STATEFUL
   ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─
                          │
         MCP ─────────────┼      A2A
         (tool calls)     │      (task lifecycle,
                          │       still stateless)
                          │
                          │      ACP (current)
                          │      (bilateral session)
                          │
                          │      ACP (evolved)
                          │      (intent graph wrapper)
                          │
                    PROTOCOL-LEVEL
```

The target quadrant: **protocol-level + stateful**. Currently empty. ACP is
the only design in that space. The evolved form (wrapper + intent graphs)
makes it more accessible without leaving the quadrant.

---

## 7. Summary: What to Take Forward

| Decision | Current ACP | Evolved ACP |
|---|---|---|
| Framing | Session layer | Commitment protocol |
| Scope | Bilateral (1:1) | Multi-agent (intent graph) |
| Adoption model | Replace existing protocols | Wrap existing protocols |
| CCS | In-memory / per-session | Directed intent graph, agent-local |
| Error handling | ErrorObject (protocol primitive) | Same, extended to graph nodes |
| Capability verification | LLM self-report | Signed credentials (optional) |
| Contract language | Flat schema + criteria string | Conditional, hierarchical |
| Trust model | Good faith | Attestation + optional notary witness |
| FIPA relationship | Unacknowledged | Acknowledged: FIPA + LLMs |

**The one-paragraph pitch for the evolved form:**

ACP is a commitment protocol that wraps existing agent communication protocols
(MCP, A2A, HTTP) and makes multi-turn agentic workflows reliable, without
requiring ecosystem-wide adoption of a new transport. It introduces three
primitives absent from current protocols: a machine-checkable contract
negotiated before execution, a structured error primitive that recovers rather
than terminates, and a persistent intent record that survives individual agent
failures. The generalized form replaces bilateral sessions with directed intent
graphs, allowing any agent in a multi-agent system to read, continue, or verify
any committed task — making recovery a property of the workflow, not of any
single agent.
