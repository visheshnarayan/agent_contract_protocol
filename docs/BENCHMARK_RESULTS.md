# ACP vs MCP Benchmark Results

> Last updated: 2026-04-12
> Full methodology: [EXPERIMENT_METHODOLOGY.md](EXPERIMENT_METHODOLOGY.md)
> Raw data: `logs/runs/` — each run has `params.json`, `results_agg.csv`, `summary.md`

---

## Experiment Timeline

| Version | Label prefix | Noise model | Noise type | ε levels | Trials | Scenarios | Key finding |
|---|---|---|---|---|---|---|---|
| V1 | `noise-sweep` | per-call | structural | 0.0–0.5 | 5 | 5 medium | Seed correlation bug; ACP degraded faster than MCP at high ε |
| V2 | `v2-ps-eps*` | per-session | structural | 0.0–0.5 | 10 | 11 (medium+hard) | ACP≈MCP; structural noise insufficient to expose FP gap |
| V4–V6 | `v4–v6-*` | per-session | **semantic** | 0.0–1.0 | 10 | 11 | **Pending — expected to show MCP FP≈ε, ACP FP≈0** |

---

## Scenarios

### Dataset-grounded (deterministic oracle — execution-based)

| Scenario | Source | Oracle | Difficulty | Semantic mutation |
|---|---|---|---|---|
| `humaneval_has_close_elements` | HumanEval/0 | Python exec + 6 unit tests | easy | `abs(a-b) < threshold` → `<=` |
| `humaneval_sort_third` | HumanEval/33 | Python exec + 5 unit tests | medium | `[::3]` → `[::2]` |
| `humaneval_fib4` | HumanEval/46 | Python exec + 6 unit tests | medium | base case `[0,0,2,0]` → `[0,1,1,0]` |
| `humaneval_derivative` | HumanEval/62 | Python exec + 5 unit tests | medium | `range(1,...)` → `range(0,...)` |
| `humaneval_circular_shift` | HumanEval/65 | Python exec + 6 unit tests | medium | direction bug |
| `spider_concert_hall` | Spider | SQLite execution | medium | `>` → `>=` in HAVING |
| `spider_student_advisor` | Spider | SQLite execution | medium | `!=` → `=` in WHERE |
| `spider_employee_manager` | Spider | SQLite execution | hard | `e.salary > m.salary` → `<` |
| `spider_department_budget` | Spider | SQLite execution | hard | `HAVING` → `WHERE` |
| `spider_product_popularity` | Spider | SQLite execution | hard | `COUNT > 2` → `COUNT >= 2` |
| `toolbench_weather_pipeline` | ToolBench-inspired | Tool sequence + logic | medium | `is_safe` flip / tool order swap |

Pass/fail is execution-based. ACP's `session_verifier` and the oracle are the same function.
`ErrorObject.description` contains the exact test failure or SQL error — no information loss.

---

## V2 Results: Per-Session Structural Noise

**Setup**: Anthropic API (Claude Sonnet 4.6), 10 trials, 11 scenarios, per-session noise cap, seed=`42+trial+hash(scenario)`.

### TCR at ε=0.5 (representative)

| Scenario | ACP TCR | MCP TCR | Δ |
|---|---|---|---|
| `humaneval_has_close_elements` | 1.00 | 1.00 | 0.00 |
| `humaneval_sort_third` | 1.00 | 1.00 | 0.00 |
| `spider_concert_hall` | 1.00 | 1.00 | 0.00 |
| `spider_student_advisor` | 1.00 | 1.00 | 0.00 |
| `toolbench_weather_pipeline` | 1.00 | 0.90 | +0.10 |
| `humaneval_fib4` | 1.00 | 1.00 | 0.00 |
| `humaneval_derivative` | 1.00 | 1.00 | 0.00 |
| `humaneval_circular_shift` | 1.00 | 1.00 | 0.00 |
| `spider_employee_manager` | 1.00 | 1.00 | 0.00 |
| `spider_department_budget` | 1.00 | 1.00 | 0.00 |
| `spider_product_popularity` | 1.00 | 1.00 | 0.00 |
| **Mean** | **1.00** | **0.99** | **+0.01** |

### Confusion matrix at ε=0.5

**All FP=0 for both protocols.** MCP committed one wrong answer (toolbench, trial 1). ACP FP=0 across all 110 trials.

| Metric | ACP | MCP |
|---|---|---|
| FP rate | 0.00 | 0.01 |
| Avg tokens | 7,099 | 660 |
| Token ratio (ACP/MCP) | 10.8× | — |

### Why structural noise doesn't expose the gap

**Structural noise** (MISSING_FIELD, SYNTAX_ERROR, etc.) corrupts the JSON format.
MCP detects this via `_is_valid()` and retries. On retry, Claude still knows the correct answer and produces it again.

**Neither protocol commits a wrong answer** — MCP recovers by blind retry, ACP by targeted ErrorObject correction. TCR and FP both look identical.

---

## Why Semantic Noise Changes Everything

**Semantic noise** (`SEMANTIC_CORRUPTION`) injects a plausible-but-wrong value into a semantically critical field while keeping the JSON structurally valid. Example:

```
Original:  {"query": "SELECT name FROM dept GROUP BY name HAVING SUM(salary) > 150000"}
Corrupted: {"query": "SELECT name FROM dept GROUP BY name WHERE SUM(salary) > 150000"}
```

- **MCP**: `_is_valid()` checks that `query` field is present → **PASSES**. MCP commits the wrong answer → **FP**.
- **ACP**: `session_verifier` executes the query against SQLite → gets `"misuse of aggregate function SUM()"` → issues `ErrorObject` with exact error → RespondingAgent fixes `WHERE` → `HAVING` → correct.

**Expected results (V5 sweep, pending):**

| ε | MCP FP rate (expected) | ACP FP rate (expected) |
|---|---|---|
| 0.0 | 0.00 | 0.00 |
| 0.2 | ≈0.20 | ≈0.00 |
| 0.4 | ≈0.40 | ≈0.00 |
| 0.6 | ≈0.60 | ≈0.00 |
| 0.8 | ≈0.80 | ≈0.00 |
| 1.0 | ≈1.00 | ≈0.00 |

This is the paper's primary claim: **ACP's execution-based verifier prevents wrong commits. MCP's structural-only validator cannot.**

---

## Token Cost

| Protocol | Avg tokens/trial (ε=0.5) | Composition |
|---|---|---|
| ACP | 7,099 | Negotiation (~3k) + Execution (~2.5k) + Correction overhead (~1.5k) |
| MCP | 660 | Single execution call + occasional retry |
| **Ratio** | **10.8×** | ACP buys reliability; MCP buys efficiency |

The relevant question for the paper: is the FP reduction worth 10× token cost?
At ε=0 (no noise), both succeed — ACP overhead is pure cost.
At ε>0 (semantic noise), MCP begins committing wrong answers — the cost of a wrong commit depends entirely on the application stakes.

---

## Confusion Matrix Definition

| Label | Condition | Interpretation |
|---|---|---|
| **TP** | Committed + oracle passed | Correct commit |
| **FP** | Committed + oracle failed | **Wrong answer committed — critical MCP failure mode** |
| **FN** | Aborted + oracle would pass last output | Strictness Tax — ACP over-rejected a correct answer |
| **TN** | Aborted + oracle also fails | Correct abort |

FP rate = FP / num_trials.
ACP target: FP ≈ 0 (execution verifier blocks wrong commits).
MCP expected: FP ≈ ε (commits whatever passes structural check).

---

## Historical: Early LM Studio Results (2026-04-09)

Pre-deterministic-oracle, LM Studio backend, 3 scenarios, ε=0.20, 3 trials.
Used an LLM-based verifier (non-deterministic). Directionally correct but methodology
had evaluation asymmetry. **Do not cite in the paper.**

| Scenario | ACP TCR | MCP TCR | Δ |
|---|---|---|---|
| product_order_json | 1.00 | 0.00 | +1.00 |
| user_profile_fetch | 0.67 | 0.33 | +0.34 |
| data_transform | 1.00 | 0.00 | +1.00 |
