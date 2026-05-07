# Negotiation Design — Open Questions and Design Discussion

> Notes from design session 2026-04-09.
> Status: discussion only, not yet implemented.

---

## The Problem Observed

The RequestingAgent rejects RespondingAgent interpretations too aggressively.
Root cause: the `evaluate_interpretation` prompt instructs the Planner to
"REJECT if ANY required element is missing, vague, or misunderstood." Given
that natural-language interpretations are inherently somewhat vague, this
causes the negotiation loop to spin through all `max_negotiation_rounds`
before either approving on the last attempt or aborting. This inflates token
cost and doesn't reflect real capability checking — it's adversarial grading
of language quality, not a genuine capability gate.

---

## Core Tension

**Option A — Remove negotiation entirely (lazy execution)**
Just run the task. If output fails verification, issue ErrorObject and correct.
- Upside: eliminates false rejections, lower token cost, faster.
- Downside: loses early detection of genuine misalignment. For expensive or
  side-effectful tasks, discovering the agent misunderstood at execution time
  is costly or irreversible.
- Paper concern: two-phase negotiation is a stated ACP primitive. Dropping it
  weakens the contribution.

**Option B — Keep negotiation, fix the prompt**
Change the rejection heuristic so the Planner only hard-rejects on demonstrable
schema incompatibility or explicit `can_execute: false`, not on vagueness.
- Preserves the FSM and commitment model.
- Preserves the paper's claim.
- Requires careful prompt tuning to avoid the over-rejection problem recurring.

**The commitment question:**
Option A does NOT remove the idea of commitment — if we keep the contract
(schema, success_criteria, constraints) as the shared agreement, then both
agents are still bound to it. The interpretation step was about verifying
the agent understood the commitment before accepting it. If we skip that,
the agent is implicitly accepting the contract by running it. Commitments
still exist; the explicit acknowledgment step is what's removed.

Whether implicit acceptance is weaker than explicit acceptance is a semantic
question, but practically: the verification step still enforces the contract
after execution. The contract is still a commitment. The two-phase ack is
a preflight check on that commitment, not the commitment itself.

---

## Proposed Model: Criticality-Gated Negotiation

Rather than always negotiating or never negotiating, gate the depth of
negotiation on the nature of the task.

### Task Criticality Dimensions

A task can be characterized along two axes:

1. **Cost of failure** — what happens if the agent produces wrong output?
   - Low: a JSON field is wrong, easy to correct with retry.
   - High: a database write, an email sent, a financial transaction, a
     long-running compute job that costs money to restart.

2. **Reversibility** — can the action be undone?
   - Reversible: pure computation, data reads, draft outputs.
   - Irreversible: writes, sends, deploys, external API calls with side effects.

These two axes give a 2x2:

```
                    REVERSIBLE          IRREVERSIBLE
                 ┌──────────────────┬──────────────────┐
  LOW COST       │  Skip negotiation│  Quick capability │
  OF FAILURE     │  Run immediately │  check only       │
                 ├──────────────────┼──────────────────┤
  HIGH COST      │  Lightweight     │  Full two-phase   │
  OF FAILURE     │  plan review     │  negotiation      │
                 └──────────────────┴──────────────────┘
```

### Protocol Behavior per Quadrant

**Quick + reversible (bottom-left):**
No negotiation. INIT → EXECUTING directly. Errors caught by verification.
Example: compute a value, generate a JSON object, fetch a read-only resource.

**Quick + irreversible (top-right):**
Capability check only (`can_execute` boolean). No plan review. If the agent
says it can do it, proceed. The irreversibility warrants a brief gate but
not a full review.
Example: send a short notification, write a small record.

**Expensive + reversible (bottom-left):**
Lightweight plan review. The agent describes its approach; the Planner reads
it and approves unless there's a structural mismatch. Vagueness is acceptable.
This is "soft negotiation" — the interpretation is a preflight memo, not a
formal commitment.
Example: a multi-step data transformation, a report generation task.

**Expensive + irreversible (top-right):**
Full two-phase negotiation. The agent must demonstrate understanding of every
constraint before execution begins. Vagueness is a valid rejection reason here
because the cost of getting it wrong is high and the action cannot be undone.
Example: financial transaction, infrastructure deployment, legal document
generation, a long model training run.

### How Criticality is Declared

The task spec (`task_spec` dict) gains two optional fields:

```python
{
    "name": "deploy_model",
    "goal": "...",
    "criticality": "high",      # "low" | "medium" | "high"
    "reversible": False,        # True | False
    ...
}
```

`ACPSession` reads these and selects a `NegotiationPolicy`:

```python
class NegotiationPolicy(Enum):
    SKIP       = "skip"         # no negotiation, straight to EXECUTING
    CAPABILITY = "capability"   # can_execute check only
    SOFT       = "soft"         # interpretation recorded, always approved
    FULL       = "full"         # current behavior, strict two-phase
```

The FSM still runs the same states — the policy just controls how strictly
`evaluate_interpretation` grades the response, and whether the loop can run
at all.

---

## On Preserving the Commitment Model

The key insight: the **contract is the commitment**, not the negotiation.

The two-phase ack (INTERPRET → APPROVE) is how we verify the agent understood
the commitment before accepting it. But the commitment itself is encoded in
the Contract object — the schema, success_criteria, and constraints. Those
still exist and are still enforced by `verify_result` regardless of whether
a full negotiation happened.

So removing or softening negotiation does NOT remove commitments. It changes
the point at which the commitment is checked: from "before execution" to
"after execution." For cheap/reversible tasks, post-execution checking is
fine. For expensive/irreversible tasks, pre-execution checking is essential.

This framing actually strengthens the protocol's intellectual coherence:
- **Contract** = the commitment (always present)
- **Negotiation** = pre-execution commitment verification (present when warranted)
- **Verification** = post-execution commitment enforcement (always present)

The paper can argue this is a more sophisticated model than always-negotiate,
because it matches how commitment verification works in practice — you don't
hire a lawyer to review every text message, but you do hire one before signing
a contract.

---

## Prompt Tuning Notes (to implement before full criticality model)

Regardless of which policy is chosen, the current prompts need tuning.

### `evaluate_interpretation` — fix the rejection heuristic

Current (over-strict):
> "REJECT if ANY required element is missing, vague, or misunderstood"

Proposed:
> "APPROVE unless the agent's stated approach would structurally produce output
> incompatible with the schema (wrong types, missing required fields, using
> unavailable tools), OR the agent explicitly states it cannot execute.
> Do NOT reject for natural-language vagueness — implementation details are
> enforced at verification, not here."

### `verify_result` — same problem, different stage

The verifier prompt can also be overly strict, rejecting outputs that are
semantically correct but phrased differently than the success_criteria expects.
The fix: ask the verifier to check structural compliance (schema) separately
from semantic compliance (criteria), and only fail on schema violations during
the first attempt. Semantic criteria can be applied with one retry's tolerance.

### `SYSTEM_PROMPT` for RequestingAgent — tone

"You are a rigorous semantic validator" sets a confrontational posture.
Soften to: "You are a collaborative protocol coordinator whose goal is to
reach a shared understanding efficiently, not to find fault."

---

## Open Questions for Later Implementation

1. Who declares task criticality — the developer, the RequestingAgent, or
   derived from the contract's `constraints` field automatically?

2. Should `NegotiationPolicy` be per-session (set at `SessionConfig`) or
   per-task (derived from `task_spec` at runtime)?

3. For the SOFT policy, does the interpretation still appear in the audit
   trail with `decision: AUTO_APPROVED`? It should, for observability.

4. Does the FSM need new states for this, or do we just skip transitions
   internally while still recording them in the CCS? The latter is cleaner —
   the FSM remains the same; the policy controls behavior within states.

5. How does this interact with the directed intent graph generalization
   (from ACP_ANALYSIS.md)? Each graph node could carry its own criticality
   tag, which is the natural extension.

---

## Status

- [ ] Prompt tuning (quick fix, do first regardless of policy decision)
- [ ] Add `criticality` and `reversible` fields to task spec schema
- [ ] Implement `NegotiationPolicy` enum and selection logic in `SessionConfig`
- [ ] Wire policy into `_run_negotiation()` in `session.py`
- [ ] Update experiments to test each policy against noise levels
- [ ] Update paper framing to reflect criticality-gated negotiation
