# From PoC to Real Protocol — ACP Architecture Design

> How to turn this Python proof-of-concept into an actual deployable protocol,
> comparable to how MCP is implemented.

---

## Where We Are vs. Where MCP Is

| | **This PoC** | **MCP (production)** | **ACP (target)** |
|---|---|---|---|
| Transport | Python function calls | stdio / HTTP+SSE | **WebSocket** |
| Message format | Python dataclasses | JSON-RPC 2.0 | JSON (custom schema) |
| State storage | In-memory dict | None (stateless) | **Redis / Postgres** |
| Session management | `ACPSession` class | None | **ACP Server process** |
| Agent communication | Same process | Subprocess / HTTP | **Network sockets** |
| SDK | None | TypeScript + Python | Python + TypeScript |
| Spec | Comments in code | TypeScript types | JSON Schema + spec doc |
| Discovery | None | Resource manifest | Out of scope (ACP is session-not-discovery) |

The biggest structural difference from MCP: **MCP is stateless and uses HTTP**.
ACP is inherently stateful, so it needs a persistent bidirectional transport.
**WebSocket** is the right choice for the same reason TCP is used instead of UDP
for reliable streams — the paper explicitly makes this analogy.

---

## The Real Protocol Stack

```
┌─────────────────────────────────────────────────────────┐
│                    APPLICATION LAYER                     │
│         RequestingAgent          RespondingAgent         │
│         (your LLM app)           (tool/service/LLM)     │
└──────────────────┬───────────────────────┬──────────────┘
                   │ ACP Python SDK        │ ACP Python SDK
                   │ (acp-client)          │ (acp-client)
┌──────────────────▼───────────────────────▼──────────────┐
│                   ACP SESSION LAYER                      │
│                                                          │
│   WebSocket connections  ──→  ACP Server Process        │
│                                    │                     │
│                               ┌────▼────┐               │
│                               │   CCS   │ (Redis)        │
│                               │  (FSM)  │               │
│                               └─────────┘               │
└─────────────────────────────────────────────────────────┘
                   │ JSON messages over WebSocket
┌──────────────────▼───────────────────────────────────────┐
│                    TRANSPORT LAYER                        │
│              WebSocket (RFC 6455)                         │
│         ws://acp-server:8765                              │
└───────────────────────────────────────────────────────────┘
```

---

## Why WebSocket, Not HTTP

MCP uses HTTP+SSE (Server-Sent Events) for remote connections. This works for
MCP because it is stateless — any request can hit any server instance.

ACP cannot use HTTP for four reasons:

1. **HTTP is request-response**: the server cannot push an `ERROR_OBJECT` to the
   agent unless the agent is actively polling. SSE is one-way (server → client only).

2. **State lives at the connection level**: the ACP session is bound to a specific
   server instance (the one holding the CCS shard for that session). HTTP load
   balancers break this unless you pin sessions ("sticky sessions"), which is
   operationally messy.

3. **Latency**: each HTTP round-trip has connection overhead. A multi-step
   negotiation+execution loop that takes 10 turns costs 10× the TCP handshake
   overhead. WebSocket amortizes this to a single handshake.

4. **The paper's TCP analogy is literal**: the session layer must behave like TCP —
   persistent, ordered, reliable delivery of protocol frames.

WebSocket gives you a persistent, full-duplex channel over a single TCP connection.
This is exactly what the ACP session model requires.

---

## Tech Stack Breakdown

### Layer 1 — Transport: WebSocket

**Library**: `websockets` (Python, asyncio-native)

```python
# server side — ACP Server
import websockets

async def acp_handler(websocket, path):
    session_id = await do_hello_handshake(websocket)
    async for raw_message in websocket:
        msg = ACPMessage.from_json(raw_message)
        response = await protocol.handle(session_id, msg)
        if response:
            await websocket.send(response.to_json())

await websockets.serve(acp_handler, "0.0.0.0", 8765)
```

**TypeScript equivalent**: `ws` library or native `WebSocket` in Node.js

```typescript
// agent side — ACP Client SDK
const ws = new WebSocket("ws://acp-server:8765");
ws.onmessage = (event) => {
  const msg = ACPMessage.parse(event.data);
  agent.handle(msg);
};
```

---

### Layer 2 — Message Format: JSON with ACP Schema

Every message over the wire is a JSON object with this envelope:

```json
{
  "acp_version": "1.0",
  "message_id": "7f3a2b",
  "session_id": "sess_2e2fca85",
  "message_type": "ERROR",
  "sender_role": "REQUESTING",
  "timestamp": "2026-04-08T12:00:00Z",
  "payload": {
    "error_code": "MISSING_FIELD",
    "description": "Required field 'quantity' absent",
    "offending_field": "quantity",
    "expected": "integer > 0",
    "received": null,
    "correction_hint": "Add 'quantity' as a positive integer"
  }
}
```

This replaces HTTP 400/500. The session stays alive. The agent receives this
`ERROR` frame and self-corrects.

**Define the schema in JSON Schema (for tooling/validation):**

```json
{
  "$schema": "http://json-schema.org/draft-07/schema",
  "$id": "https://acp-protocol.org/schemas/message.json",
  "type": "object",
  "required": ["acp_version", "message_id", "session_id", "message_type", "sender_role"],
  "properties": {
    "acp_version": { "type": "string", "enum": ["1.0"] },
    "message_type": {
      "type": "string",
      "enum": ["HELLO", "CONTRACT", "INTERPRET", "APPROVE", "REJECT",
               "CONTRACT_REV", "BEGIN_TASK", "END_TASK", "HOLD", "RESUME",
               "RESULT", "ERROR", "COMMIT", "ABORT"]
    },
    "sender_role": { "type": "string", "enum": ["REQUESTING", "RESPONDING"] },
    "session_id": { "type": "string" },
    "payload": { "type": "object" }
  }
}
```

---

### Layer 3 — ACP Server: FastAPI + WebSockets + Redis

The ACP Server is the stateful proxy from the paper. It manages:
- WebSocket connections from both agents
- The CCS (session state store)
- FSM enforcement (routing messages, validating transitions)
- Retry limits and session termination

**Stack**: FastAPI + `websockets` + Redis + Pydantic

```python
# acp_server/main.py
from fastapi import FastAPI, WebSocket
import redis.asyncio as redis

app = FastAPI()
ccs_store = redis.Redis(host="localhost", port=6379, decode_responses=True)

@app.websocket("/session/{session_id}")
async def session_endpoint(websocket: WebSocket, session_id: str):
    await websocket.accept()
    # Route messages between the two agents connected to this session
    async for data in websocket.iter_text():
        msg = ACPMessage.model_validate_json(data)
        await route_message(session_id, msg, websocket)
```

**Why Redis for CCS?**
- Survives server restarts (Principle 1: persistent context handles)
- Supports pub/sub (pushing ERROR frames to the correct WebSocket)
- TTL support (auto-expire abandoned sessions)
- Horizontal scaling: any server instance can read any session's state

**CCS Redis key schema:**
```
acp:session:{session_id}:state       → "EXECUTING"
acp:session:{session_id}:contract    → JSON blob (current contract)
acp:session:{session_id}:revisions   → JSON list
acp:session:{session_id}:errors      → JSON list
acp:session:{session_id}:audit       → JSON list
```

---

### Layer 4 — SDK: `acp-python`

The SDK is what application developers use. It wraps the WebSocket connection
and exposes a clean interface for building ACP agents.

```python
# Developer-facing API (acp-python SDK)
from acp import ACPClient, Contract

async def my_responding_agent():
    async with ACPClient("ws://acp-server:8765") as client:
        # Register as a responding agent
        async for session in client.sessions():
            contract = await session.receive_contract()

            # (a) capability check
            await session.interpret(can_execute=True, understanding="I will...")

            # Wait for APPROVE
            await session.wait_for_agreed()

            # Execute task
            result = await do_my_work(contract)
            await session.submit_result(result)

            # Handle ErrorObjects within same session (no restart)
            async for error in session.errors():
                corrected = await self_correct(result, error)
                await session.submit_result(corrected)
```

**SDK internals:**
- Maintains WebSocket connection
- Handles reconnection with same `session_id` (Principle 1)
- Deserializes incoming frames into typed objects
- Abstracts FSM state — developer sees clean `session.wait_for_agreed()` not raw state transitions

---

### Layer 5 — Formal Spec

MCP publishes TypeScript type definitions as the source of truth.
ACP should do the same.

**Recommended approach:**
1. Write types in TypeScript (widest tooling support)
2. Generate JSON Schema from TypeScript types (using `ts-json-schema-generator`)
3. Generate Python Pydantic models from JSON Schema (using `datamodel-code-generator`)
4. SDKs in both languages stay in sync automatically

```typescript
// acp-spec/types.ts

export type SessionState =
  | "INIT" | "NEGOTIATING" | "AGREED"
  | "EXECUTING" | "HOLD" | "VERIFYING"
  | "COMMITTED" | "ABORTED";

export type MessageType =
  | "HELLO" | "CONTRACT" | "INTERPRET"
  | "APPROVE" | "REJECT" | "CONTRACT_REV"
  | "BEGIN_TASK" | "END_TASK" | "HOLD" | "RESUME"
  | "RESULT" | "ERROR" | "COMMIT" | "ABORT";

export type ErrorCode =
  | "SCHEMA_VIOLATION" | "MISSING_FIELD" | "WRONG_TYPE"
  | "HALLUCINATED_TOOL" | "INVALID_TOOL_CALL" | "SYNTAX_ERROR"
  | "SEMANTIC_ERROR" | "PLAN_TOO_VAGUE" | "CAPABILITY_MISMATCH"
  | "VERIFICATION_FAILED" | "RETRY_LIMIT_EXCEEDED";

export interface ACPMessage {
  acp_version: "1.0";
  message_id: string;
  session_id: string;
  message_type: MessageType;
  sender_role: "REQUESTING" | "RESPONDING";
  timestamp: string; // ISO 8601
  payload: Record<string, unknown>;
}

export interface ErrorObject {
  error_code: ErrorCode;
  description: string;
  correction_hint: string;
  offending_field?: string;
  expected?: unknown;
  received?: unknown;
}

export interface Contract {
  revision: number;
  parent_revision?: number;
  task_description: string;
  output_schema: Record<string, string>;
  success_criteria: string;
  available_tools: string[];
  constraints: string[];
}
```

---

## Implementation Phases

### Phase 1 — This PoC (done)
- Python dataclasses for all types
- In-memory CCS
- Agents in the same process
- Function call "transport"
- Validates the protocol semantics

### Phase 2 — Network Transport
Add the WebSocket layer. Agents run as separate processes and communicate
over `ws://`.

**New files needed:**
```
acp_server/
  main.py          ← FastAPI + WebSocket server
  router.py        ← message routing between agent sockets
  ccs_redis.py     ← Redis-backed CCS (drop-in for current in-memory CCS)
acp_client/
  client.py        ← WebSocket client (wraps acp.session)
  connection.py    ← reconnection logic with session_id resume
```

**New dependencies:**
```toml
"fastapi>=0.110",
"websockets>=12.0",
"redis[asyncio]>=5.0",
"uvicorn>=0.29",
```

**What stays the same:** all of `acp/primitives.py`, `acp/fsm.py`, `acp/ccs.py`
only need minor changes (CCS becomes async, backed by Redis instead of dict).

### Phase 3 — Formal Spec + Multi-language SDKs
- TypeScript spec (`acp-spec/`)
- Generated JSON Schema
- TypeScript SDK (`acp-js/`)
- Publish to PyPI and npm

### Phase 4 — Production Hardening
- Redis Cluster for CCS (horizontal scaling)
- Session affinity at the load balancer (Nginx `sticky` or Traefik)
- TLS on WebSocket (`wss://`)
- Auth: JWT per session (agent proves identity on `HELLO`)
- Rate limiting on session creation
- Metrics: Prometheus + Grafana (sessions/sec, error rate, retry rate)

---

## Comparison with MCP Architecture

| Concern | MCP | ACP |
|---|---|---|
| Transport | HTTP + SSE | **WebSocket** |
| Statefulness | Stateless (client manages) | **Stateful (CCS on server)** |
| Error handling | HTTP 400/500 → exception | **ERROR frame → session continues** |
| Agent memory on failure | Lost | **Preserved in CCS** |
| Retry mechanism | Application layer | **Protocol layer** |
| Discovery | Resource manifest | Not needed (session-based) |
| Spec source of truth | TypeScript types | TypeScript types + JSON Schema |
| Reference implementation | TypeScript | Python (this repo) |
| SDK languages | Python, TypeScript, Java... | Python → TypeScript next |
| Server | MCP host process | FastAPI + WebSocket + Redis |
| Scaling | Stateless → easy horizontal | Session-affinity → harder but solvable |

---

## Minimum Viable Real Protocol (next concrete step)

The smallest meaningful step from this PoC to a real protocol is **Phase 2**:
run the two agents as separate processes communicating over WebSocket,
with the CCS living in the server.

**What to build (order matters):**

1. `acp_server/ccs_redis.py` — swap `dict` for Redis `hset/hget`
2. `acp_server/main.py` — FastAPI WebSocket endpoint, one handler per session
3. `acp_server/router.py` — match REQUESTING ↔ RESPONDING agent connections
4. `acp_client/client.py` — `async with ACPClient(url) as c:` wrapping `websockets`
5. Update `acp/session.py` to be async (`async def run(...)`)
6. Test: `python agent_a.py` in terminal 1, `python agent_b.py` in terminal 2

That gives you a real, network-level demonstration of the session layer
that is structurally identical to how MCP works — except stateful.

---

## Where Does the CCS Live? — System Design Options

The Central Contract Store is the most important placement decision in a
production ACP deployment. It determines fault tolerance, latency, consistency
semantics, and how "agentic" the system actually is.

The key tension: **the CCS must survive individual agent failures** (that is the
whole point of ACP), but centralizing it creates its own failure modes and
introduces a component that agents must trust and depend on.

---

### Option A — Agent-Local CCS (Preferred for Autonomy)

Each agent maintains its own copy of the session state. The CCS is embedded in
the agent process, not in any shared infrastructure.

```
┌────────────────────────┐         ┌────────────────────────┐
│   RequestingAgent      │         │   RespondingAgent      │
│                        │         │                        │
│  ┌──────────────────┐  │ ←─────→ │  ┌──────────────────┐  │
│  │  Local CCS       │  │   ACP   │  │  Local CCS       │  │
│  │  (SQLite / file) │  │  msgs   │  │  (SQLite / file) │  │
│  └──────────────────┘  │         │  └──────────────────┘  │
└────────────────────────┘         └────────────────────────┘
```

Both agents maintain their own view of the session, synchronized by the ACP
message exchange itself. There is no third process. The contract, FSM state,
and audit trail live inside each agent's local store (SQLite is ideal — it
is a single file, ACID-compliant, zero dependencies).

**How consistency works:** the ACP message protocol *is* the replication
mechanism. When the Requesting agent sends `APPROVE`, both agents advance
their local FSM to `AGREED`. Divergence is impossible if the protocol is
followed — illegal transitions raise `InvalidTransitionError` just as now.

**Storage per agent:**
```
~/.acp/sessions/{session_id}.db    ← SQLite, one file per session
  table: state          (current FSM state)
  table: contract       (current contract + all revisions)
  table: error_log      (all ErrorObjects issued)
  table: audit_trail    (all events, immutable append-only)
```

**Pros:**
- No shared infrastructure. Agents are fully autonomous.
- Consistent with the paper's framing — "agents that survive individual
  context loss" means the agent itself holds the recovery anchor, not a
  third service.
- Works in air-gapped, embedded, or edge deployments.
- SQLite is trivially portable — the session file can be copied, backed up,
  or transferred to a new host if the agent migrates.
- Zero operational overhead: no Redis to run, no network dependency for
  state reads.

**Cons:**
- No single authoritative source during a disputed state. If messages are
  lost or reordered, the two local CCS instances can diverge. Requires
  explicit sequence numbers and acknowledgment on every ACP frame.
- A third party (auditor, orchestrator) cannot inspect session state without
  querying one of the agents directly.
- Does not scale naturally to multi-agent fan-out (one Requesting agent
  talking to many Responding agents in parallel sessions).

**When to use:** default choice for peer-to-peer agentic workflows where
autonomy and portability matter more than central observability. Matches the
spirit of the paper most closely.

---

### Option B — Central Gateway CCS

A dedicated ACP server process owns all session state. Agents are thin
clients — they speak ACP over WebSocket but hold no local state beyond
the current conversation turn.

```
              ┌─────────────────────────────────┐
              │         ACP Gateway             │
              │                                 │
Agent A ─────→│  FSM + CCS (Redis / Postgres)  │←───── Agent B
              │  Audit log                      │
              │  Session registry               │
              └─────────────────────────────────┘
```

The gateway is the single source of truth. Agents authenticate on connect
(`HELLO` carries a JWT), the gateway validates every FSM transition, and
all ErrorObjects are routed through it.

**Pros:**
- Central observability: one place to query all active sessions, metrics,
  and audit trails. Excellent for research and debugging.
- Simpler agent implementation — agents do not need to implement CCS logic
  at all. The SDK is just a WebSocket client.
- Easy to add cross-session features: rate limiting, session quotas,
  anomaly detection across all traffic.
- Straightforward horizontal scaling of the gateway (Redis handles shared
  state, gateway instances are stateless at the application layer).

**Cons:**
- The gateway is a single point of failure. If it goes down, all sessions
  are disrupted — the opposite of the paper's resilience argument.
- Agents are no longer autonomous. They cannot operate without network access
  to the gateway.
- Introduces a trust boundary: agents must trust the gateway to faithfully
  relay messages and not tamper with contracts.
- Latency: every message goes gateway → Redis → gateway instead of agent → agent.

**When to use:** research environments, enterprise deployments where central
audit is required, or systems where agents are thin (e.g., browser-based
or embedded devices with no local storage).

---

### Option C — Hybrid: Agent-Local + Witnessed by a Notary

Agents maintain local CCS (Option A), but periodically anchor a cryptographic
hash of their state to a lightweight notary service. The notary does not hold
the full state — only a hash and a sequence number.

```
Agent A: local CCS ──hash──→ Notary  ←──hash── Agent B: local CCS
                                │
                          "At seq=7, A and B
                           both had hash=abc123"
```

On dispute or recovery, an agent presents its local CCS. The notary can
verify the hash matches the last witnessed state, confirming the local copy
has not been tampered with.

**Pros:**
- Agents remain autonomous (local CCS), but disputes are resolvable without
  trusting either agent's self-report.
- Notary is lightweight — it stores only `(session_id, seq, hash, timestamp)`,
  not the full session data. Can be a simple append-only log service or even
  a blockchain if tamper-evidence is critical.
- Enables auditability without centralized state ownership.

**Cons:**
- Requires both agents to implement hash commitment logic.
- Notary must be available for recovery (still a dependency, just a lighter one).
- More complex protocol: adds a `WITNESS` message type to the ACP vocabulary.

**When to use:** high-stakes agentic transactions (financial, legal, medical)
where neither agent should be able to unilaterally rewrite history, but full
centralization is unacceptable.

---

### Option D — Embedded in the Orchestration Framework

If agents already run inside an orchestration layer (LangGraph, CrewAI,
AutoGen, Temporal workflows), the CCS lives inside that framework's state store.

```
LangGraph / Temporal
  │
  ├── Agent A node ──┐
  │                  │── ACP session state in workflow checkpoint store
  └── Agent B node ──┘
```

ACP becomes a set of typed edges and reducers in the workflow graph, rather
than a separate protocol server. The orchestrator's checkpointing mechanism
(e.g., Temporal's event history) plays the role of the CCS audit trail.

**Pros:**
- No new infrastructure. Leverages existing fault tolerance.
- Workflow replay is free — Temporal can replay an entire ACP session from
  its event history.
- Natural integration with existing agentic engineering practices.

**Cons:**
- Tight coupling to the orchestration framework. ACP stops being a
  transport-agnostic protocol and becomes framework-specific middleware.
- Harder to implement across heterogeneous agent frameworks (what if Agent A
  is LangGraph and Agent B is an AutoGen agent in another org?).

**When to use:** internal deployments where all agents are already in one
framework and cross-org interoperability is not a goal.

---

### Decision Matrix

| Criterion | Agent-Local (A) | Central Gateway (B) | Hybrid Notary (C) | Framework-Embedded (D) |
|---|---|---|---|---|
| Agent autonomy | High | Low | High | Medium |
| Central observability | Low | High | Medium | Medium |
| Operational complexity | Low | Medium | Medium | Low |
| Fault tolerance | High | Medium | High | High |
| Cross-org interoperability | High | High | High | Low |
| Trust model | Peer-to-peer | Trust the gateway | Neither party | Trust the orchestrator |
| Best for | Edge / autonomous agents | Research / enterprise audit | High-stakes transactions | Monolithic internal systems |

**Recommendation for this project:** start with **Option A** (agent-local SQLite)
for the real protocol implementation. It is the most faithful to the paper's
core argument — that reliability should be a property of the session layer,
not of shared infrastructure. Central observability can be added later as an
optional `WITNESS` hook that reports hashes to a lightweight log service.

---

## Concrete Next Steps

### Step 1 — Wire Format (no new infrastructure)

Before adding any network code, define the actual ACP wire format as a
JSON Schema and update the Python dataclasses to serialize to/from it.
This makes the protocol concrete and language-agnostic.

**Files to create:**
```
spec/
  message.schema.json      ← ACP envelope schema
  contract.schema.json     ← Contract payload schema
  error_object.schema.json ← ErrorObject payload schema
  session_state.schema.json
```

**Files to update:**
- `acp/primitives.py` — add `to_wire()` / `from_wire()` methods to each dataclass
- Add `jsonschema` validation in `ACPSession._transition()` (validate outgoing frames)

This step costs nothing to run and makes Phase 2 much cleaner.

---

### Step 2 — Agent-Local CCS (SQLite)

Replace the in-memory `dict` in `ccs.py` with a SQLite-backed store.
Session files live at `~/.acp/sessions/{session_id}.db`.

**What changes:**
- `acp/ccs.py` — swap `dict` for `sqlite3` (stdlib, no new dependency)
- Session creation writes the DB file; finalization closes it
- Audit trail becomes an append-only SQL table — queryable after the run
- `run.json` logging now supplements the DB rather than being the only record

**What does not change:** `ACPSession`, the FSM, all agents. The CCS
interface (`set_contract`, `log_error`, `get_audit_trail`) stays identical.

This is the single most important step for the real protocol — it makes
sessions recoverable without any network infrastructure.

---

### Step 3 — Separate Agent Processes (WebSocket transport)

Split the demo into three terminal processes:

```
Terminal 1:  python -m acp_server          ← WebSocket router (no CCS logic)
Terminal 2:  python -m agents.requesting   ← RequestingAgent with local SQLite CCS
Terminal 3:  python -m agents.responding   ← RespondingAgent with local SQLite CCS
```

The server is a **dumb router** — it matches pairs of agents into sessions and
forwards ACP frames between them. It does not own the CCS. Each agent holds
its own SQLite DB.

**New files:**
```
acp_server/
  router.py      ← WebSocket server, session pairing, frame forwarding
acp_client/
  client.py      ← connects to router, sends/receives ACPMessage JSON
  session_peer.py ← peer-facing ACPSession (replaces current orchestrator role)
```

**The FSM still runs inside each agent process** (not in the router). Each
agent enforces its own view of valid transitions and rejects illegal frames.

---

### Step 4 — Formal Spec Publication

Once Step 3 works end-to-end, extract the spec:

1. Write TypeScript types from `acp/primitives.py` (manual, one-time)
2. Generate JSON Schema with `ts-json-schema-generator`
3. Generate Python Pydantic models from JSON Schema with `datamodel-code-generator`
4. Publish spec to a GitHub repo (`acp-protocol/spec`)
5. Publish SDK to PyPI (`acp-python`) and npm (`@acp-protocol/sdk`)

At this point ACP is a real protocol — any agent in any language can implement
it by reading the spec, without depending on this repository.

---

### Step 5 — Observability Layer (Optional, additive)

Add an opt-in `WITNESS` message type. After each FSM transition, the agent
sends a `WITNESS` frame to a lightweight log service:

```json
{
  "message_type": "WITNESS",
  "session_id": "sess_2e2fca85",
  "seq": 7,
  "state": "VERIFYING",
  "state_hash": "sha256:abc123...",
  "timestamp": "2026-04-08T12:00:00Z"
}
```

The witness service stores only this envelope — not the full session data.
This gives central observability without centralizing the CCS.

The existing `RunLogger` can be extended to emit `WITNESS` frames alongside
its current `protocol_event` and `analysis_event` calls, making this a
non-breaking addition.

---

## Summary — Ordered Priority

| # | Step | Effort | What it unlocks |
|---|---|---|---|
| 1 | Wire format (JSON Schema) | Low | Language-agnostic spec, validation in tests |
| 2 | Agent-local CCS (SQLite) | Low | Real session recovery, queryable audit trail |
| 3 | Separate processes (WebSocket) | Medium | Actual network protocol demonstration |
| 4 | Formal spec + SDK publication | Medium | External adoption, paper artifact |
| 5 | Witness / observability layer | Low (additive) | Central visibility without central state |

Steps 1 and 2 can be done without changing anything about how the current
demo runs — they are backward-compatible improvements to the data layer.
Step 3 is the first thing that requires new infrastructure.
