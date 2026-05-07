"""
run_experiments.py
==================

Declarative experiment registry and runner for ACP vs MCP research.

WORKFLOW
--------
  # See all experiments and their status
  uv run python3 run_experiments.py list

  # Run a single experiment by id
  uv run python3 run_experiments.py run v2-baseline

  # Run all experiments in a version group
  uv run python3 run_experiments.py run --version v3

  # Run all pending experiments in order
  uv run python3 run_experiments.py run --all

  # Show detailed status and output dirs for completed runs
  uv run python3 run_experiments.py status

  # Aggregate graphs for a version group
  uv run python3 run_experiments.py analyze v3

STATUS FILE
-----------
  experiments/log.json  — machine-readable status of every experiment
  experiments/log.md    — human-readable changelog, append-only

ADDING EXPERIMENTS
------------------
  Add an entry to EXPERIMENT_REGISTRY below.  Fields:
    id          Unique short id, e.g. "v3-semantic-sweep"
    version     Group tag, e.g. "v1", "v2", "v3"
    label       --label passed to run_tests.py (used in logs/runs/ dir name)
    purpose     One sentence: what question this experiment answers
    hypothesis  What we expect to see (for the paper)
    scenarios   List of scenario names
    noise       float
    trials      int
    extra_flags List of extra CLI flags for run_tests.py, e.g. ["--semantic-noise-only"]
    analysis_prefix  Label prefix for analyze_runs.py (group with other runs)
"""

from __future__ import annotations

import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional

ROOT     = Path(__file__).parent
LOGS_DIR = ROOT / "logs"
EXP_DIR  = ROOT / "experiments"
LOG_JSON = EXP_DIR / "log.json"
LOG_MD   = EXP_DIR / "log.md"

# ── All scenarios (for convenience groups) ────────────────────────────────────

SCENARIOS_MEDIUM = [
    "humaneval_has_close_elements",
    "humaneval_sort_third",
    "spider_concert_hall",
    "spider_student_advisor",
    "toolbench_weather_pipeline",
]

SCENARIOS_HARD = [
    "humaneval_fib4",
    "humaneval_derivative",
    "humaneval_circular_shift",
    "spider_employee_manager",
    "spider_department_budget",
    "spider_product_popularity",
]

SCENARIOS_ALL = SCENARIOS_MEDIUM + SCENARIOS_HARD


# ══════════════════════════════════════════════════════════════════════════════
# EXPERIMENT REGISTRY
# Add new experiments here.  Order determines default run order.
# ══════════════════════════════════════════════════════════════════════════════

EXPERIMENT_REGISTRY: list[dict] = [

    # ── V1: Initial per-call noise sweeps (historical, for reference) ──────
    # These were run manually before this script existed.
    # Status will be marked as 'done_external' — logged but not re-runnable.
    {
        "id":       "v1-baseline",
        "version":  "v1",
        "label":    "v1_iter1_nr00_mr3_mn3",
        "purpose":  "Baseline (ε=0) validation: confirm both protocols achieve TCR=1.00 on original 5 scenarios",
        "hypothesis": "ACP and MCP should both hit TCR=1.00 at zero noise, confirming oracle correctness",
        "scenarios": SCENARIOS_MEDIUM,
        "noise":    0.0,
        "trials":   5,
        "extra_flags": [],
        "analysis_prefix": "v1",
        "status":   "done_external",
        "note":     "Run manually 2026-04-10 before this script existed",
    },
    {
        "id":       "v1-noise-sweep",
        "version":  "v1",
        "label":    "noise-sweep",
        "purpose":  "Per-call noise sweep ε∈{0.1,0.2,0.3,0.5} on original 5 scenarios",
        "hypothesis": "ACP TCR degrades less than MCP under per-call noise. Hypothesis was NOT confirmed — both degraded equally due to seed correlation bug.",
        "scenarios": SCENARIOS_MEDIUM,
        "noise":    None,  # sweep — run manually in a loop
        "trials":   5,
        "extra_flags": [],
        "analysis_prefix": "noise-sweep",
        "status":   "done_external",
        "note":     "Per-call noise. Seed correlation bug (all scenarios shared seed 42+t). Results later invalidated.",
    },

    # ── V2: Per-session noise, seed fix, 11 scenarios ─────────────────────
    {
        "id":       "v2-baseline",
        "version":  "v2",
        "label":    "v2-ps-eps0",
        "purpose":  "Baseline (ε=0, per-session) on all 11 scenarios including 6 new hard tasks",
        "hypothesis": "Both protocols should achieve TCR=1.00. Confirms new scenarios and oracle verifiers are correct.",
        "scenarios": SCENARIOS_ALL,
        "noise":    0.0,
        "trials":   10,
        "extra_flags": ["--noise-per-session"],
        "analysis_prefix": "v2-ps-eps",
        "status":   "done_external",
        "note":     "Run 2026-04-11. All TCR=1.00. Confirmed oracle correctness on hard scenarios.",
    },
    {
        "id":       "v2-ps-eps0.1",
        "version":  "v2",
        "label":    "v2-ps-eps0.1",
        "purpose":  "Per-session structural noise ε=0.1, all 11 scenarios, 10 trials",
        "hypothesis": "Structural noise (per-session) should show small TCR gap. Expected MCP FP=0 — baseline for semantic noise comparison.",
        "scenarios": SCENARIOS_ALL,
        "noise":    0.1,
        "trials":   10,
        "extra_flags": ["--noise-per-session"],
        "analysis_prefix": "v2-ps-eps",
        "status":   "done_external",
        "note":     "Run 2026-04-11/12. Results nearly identical ACP≈MCP — model self-corrects on structural noise alone.",
    },
    {
        "id":       "v2-ps-eps0.2",
        "version":  "v2",
        "label":    "v2-ps-eps0.2",
        "purpose":  "Per-session structural noise ε=0.2",
        "hypothesis": "Same as 0.1 — structural noise insufficient to expose FP gap",
        "scenarios": SCENARIOS_ALL,
        "noise":    0.2,
        "trials":   10,
        "extra_flags": ["--noise-per-session"],
        "analysis_prefix": "v2-ps-eps",
        "status":   "done_external",
        "note":     "Run 2026-04-12. ACP≈MCP. Confirmed: structural noise alone insufficient.",
    },
    {
        "id":       "v2-ps-eps0.3",
        "version":  "v2",
        "label":    "v2-ps-eps0.3",
        "purpose":  "Per-session structural noise ε=0.3",
        "hypothesis": "Marginal gap expected. Confirmed near-zero gap.",
        "scenarios": SCENARIOS_ALL,
        "noise":    0.3,
        "trials":   10,
        "extra_flags": ["--noise-per-session"],
        "analysis_prefix": "v2-ps-eps",
        "status":   "done_external",
        "note":     "Run 2026-04-12.",
    },
    {
        "id":       "v2-ps-eps0.5",
        "version":  "v2",
        "label":    "v2-ps-eps0.5",
        "purpose":  "Per-session structural noise ε=0.5, all 11 scenarios",
        "hypothesis": "At ε=0.5 noise fires on ~half of all sessions. Still near-zero gap — confirms structural noise cannot expose MCP FP problem.",
        "scenarios": SCENARIOS_ALL,
        "noise":    0.5,
        "trials":   10,
        "extra_flags": ["--noise-per-session"],
        "analysis_prefix": "v2-ps-eps",
        "status":   "done_external",
        "note":     "Run 2026-04-12. Final V2 result: ACP=1.00 MCP=0.99. Key insight: need semantic noise.",
    },

    # ── V3: Semantic noise — the primary FP-rate experiment ───────────────
    # Core thesis: MCP _is_valid() only checks field presence.
    # SEMANTIC_CORRUPTION injects plausible-but-wrong content (structurally valid).
    # MCP commits → FP. ACP oracle catches → ErrorObject → correct.
    # This is the paper's primary result figure.
    {
        "id":       "v3-semantic-baseline",
        "version":  "v3",
        "label":    "v3-semantic-eps0",
        "purpose":  "Semantic noise baseline (ε=0): confirm TCR=1.00 for both with no noise",
        "hypothesis": "Both protocols TCR=1.00 at ε=0. Confirms semantic verifiers work before adding noise.",
        "scenarios": SCENARIOS_ALL,
        "noise":    0.0,
        "trials":   10,
        "extra_flags": ["--noise-per-session", "--semantic-noise-only"],
        "analysis_prefix": "v3-semantic",
        "status":   "pending",
    },
    {
        "id":       "v3-semantic-eps0.2",
        "version":  "v3",
        "label":    "v3-semantic-eps0.2",
        "purpose":  "Semantic noise ε=0.2: 20% of sessions get a plausible-but-wrong output injected",
        "hypothesis": "MCP FP rate ≈ 0.2 (commits wrong answers). ACP FP ≈ 0.0 (oracle catches all).",
        "scenarios": SCENARIOS_ALL,
        "noise":    0.2,
        "trials":   10,
        "extra_flags": ["--noise-per-session", "--semantic-noise-only"],
        "analysis_prefix": "v3-semantic",
        "status":   "pending",
    },
    {
        "id":       "v3-semantic-eps0.4",
        "version":  "v3",
        "label":    "v3-semantic-eps0.4",
        "purpose":  "Semantic noise ε=0.4",
        "hypothesis": "MCP FP rate ≈ 0.4. ACP FP ≈ 0.0. Gap widens linearly.",
        "scenarios": SCENARIOS_ALL,
        "noise":    0.4,
        "trials":   10,
        "extra_flags": ["--noise-per-session", "--semantic-noise-only"],
        "analysis_prefix": "v3-semantic",
        "status":   "pending",
    },
    {
        "id":       "v3-semantic-eps0.6",
        "version":  "v3",
        "label":    "v3-semantic-eps0.6",
        "purpose":  "Semantic noise ε=0.6",
        "hypothesis": "MCP FP rate ≈ 0.6. ACP FP ≈ 0.0.",
        "scenarios": SCENARIOS_ALL,
        "noise":    0.6,
        "trials":   10,
        "extra_flags": ["--noise-per-session", "--semantic-noise-only"],
        "analysis_prefix": "v3-semantic",
        "status":   "pending",
    },
    {
        "id":       "v3-semantic-eps0.8",
        "version":  "v3",
        "label":    "v3-semantic-eps0.8",
        "purpose":  "Semantic noise ε=0.8",
        "hypothesis": "MCP FP rate ≈ 0.8. ACP FP ≈ 0.0. Near-ceiling for MCP.",
        "scenarios": SCENARIOS_ALL,
        "noise":    0.8,
        "trials":   10,
        "extra_flags": ["--noise-per-session", "--semantic-noise-only"],
        "analysis_prefix": "v3-semantic",
        "status":   "pending",
    },
    {
        "id":       "v3-semantic-eps1.0",
        "version":  "v3",
        "label":    "v3-semantic-eps1.0",
        "purpose":  "Semantic noise ε=1.0: every session gets one semantic corruption",
        "hypothesis": "MCP FP rate ≈ 1.0 (every session commits wrong answer). ACP FP = 0.0. Maximum gap.",
        "scenarios": SCENARIOS_ALL,
        "noise":    1.0,
        "trials":   10,
        "extra_flags": ["--noise-per-session", "--semantic-noise-only"],
        "analysis_prefix": "v3-semantic",
        "status":   "pending",
    },

    # ── V3b: Mixed noise (structural + semantic) — realistic setting ───────
    {
        "id":       "v3b-mixed-eps0.3",
        "version":  "v3b",
        "label":    "v3b-mixed-eps0.3",
        "purpose":  "Mixed noise ε=0.3: both structural and semantic noise types active",
        "hypothesis": "Realistic deployment scenario. MCP FP rate lower than pure semantic but still significant. ACP FP ≈ 0.",
        "scenarios": SCENARIOS_ALL,
        "noise":    0.3,
        "trials":   10,
        "extra_flags": ["--noise-per-session"],
        "analysis_prefix": "v3b-mixed",
        "status":   "pending",
    },
    {
        "id":       "v3b-mixed-eps0.5",
        "version":  "v3b",
        "label":    "v3b-mixed-eps0.5",
        "purpose":  "Mixed noise ε=0.5: realistic high-noise setting",
        "hypothesis": "MCP FP rate significant. ACP FP ≈ 0. Both TCR similar — FP is the differentiator.",
        "scenarios": SCENARIOS_ALL,
        "noise":    0.5,
        "trials":   10,
        "extra_flags": ["--noise-per-session"],
        "analysis_prefix": "v3b-mixed",
        "status":   "pending",
    },

    # ── V4: FP mechanism validation ────────────────────────────────────────
    # Goal: prove the semantic noise mechanism actually fires correctly before
    # running the full sweep. Use ε=1.0 (every session gets corrupted) so the
    # FP signal is unambiguous. Run only the 3 most discriminating scenarios.
    # Expected: MCP FP ≈ 1.0, ACP FP = 0.0 on every scenario.
    # If MCP FP < 0.8, the semantic corruption is not landing correctly and
    # we need to debug _mutate_code / _mutate_sql before the full sweep.
    {
        "id":       "v4-fp-mechanism-code",
        "version":  "v4",
        "label":    "v4-fp-mech-code",
        "purpose":  "FP mechanism check: semantic noise ε=1.0 on code scenarios only",
        "hypothesis": "MCP FP = 1.0 (every committed answer is wrong). ACP FP = 0.0. Confirms _mutate_code fires.",
        "scenarios": [
            "humaneval_has_close_elements",  # abs(a-b) < threshold → <=
            "humaneval_derivative",           # range(1,...) → range(0,...)
            "humaneval_fib4",                 # base case mutation
        ],
        "noise":    1.0,
        "trials":   5,
        "extra_flags": ["--noise-per-session", "--semantic-noise-only"],
        "analysis_prefix": "v4-fp-mech",
        "status":   "pending",
    },
    {
        "id":       "v4-fp-mechanism-sql",
        "version":  "v4",
        "label":    "v4-fp-mech-sql",
        "purpose":  "FP mechanism check: semantic noise ε=1.0 on SQL scenarios only",
        "hypothesis": "MCP FP = 1.0. ACP FP = 0.0. Confirms _mutate_sql fires (HAVING→WHERE, >→>=).",
        "scenarios": [
            "spider_department_budget",    # HAVING SUM > 150000 → WHERE SUM > 150000
            "spider_product_popularity",   # COUNT > 2 → COUNT >= 2
            "spider_employee_manager",     # e.salary > m.salary → e.salary < m.salary
        ],
        "noise":    1.0,
        "trials":   5,
        "extra_flags": ["--noise-per-session", "--semantic-noise-only"],
        "analysis_prefix": "v4-fp-mech",
        "status":   "pending",
    },
    {
        "id":       "v4-fp-mechanism-tool",
        "version":  "v4",
        "label":    "v4-fp-mech-tool",
        "purpose":  "FP mechanism check: semantic noise ε=1.0 on tool/boolean scenarios",
        "hypothesis": "MCP FP = 1.0. ACP FP = 0.0. Confirms boolean flip and tool-order swap fire.",
        "scenarios": [
            "toolbench_weather_pipeline",  # is_safe flip, tools_called swap
        ],
        "noise":    1.0,
        "trials":   5,
        "extra_flags": ["--noise-per-session", "--semantic-noise-only"],
        "analysis_prefix": "v4-fp-mech",
        "status":   "pending",
    },

    # ── V5: Full semantic noise sweep (primary paper figure) ───────────────
    # Run only after V4 confirms the FP mechanism works correctly.
    # This produces the main FP-rate vs ε curve for the paper.
    # ε ∈ {0.0, 0.2, 0.4, 0.6, 0.8, 1.0}, 10 trials, all 11 scenarios.
    # Expected: MCP FP rate ≈ ε (linear). ACP FP rate ≈ 0 at all ε.
    {
        "id":       "v5-semantic-sweep-eps0.0",
        "version":  "v5",
        "label":    "v5-sem-eps0.0",
        "purpose":  "Full semantic sweep — baseline (ε=0): both TCR=1.00, FP=0",
        "hypothesis": "Zero noise → zero FP for both. Sets baseline for the FP curve.",
        "scenarios": SCENARIOS_ALL,
        "noise":    0.0,
        "trials":   10,
        "extra_flags": ["--noise-per-session", "--semantic-noise-only"],
        "analysis_prefix": "v5-semantic-sweep",
        "status":   "pending",
    },
    {
        "id":       "v5-semantic-sweep-eps0.2",
        "version":  "v5",
        "label":    "v5-sem-eps0.2",
        "purpose":  "Full semantic sweep — ε=0.2",
        "hypothesis": "MCP FP ≈ 0.2. ACP FP ≈ 0. TCR similar — FP is the differentiator.",
        "scenarios": SCENARIOS_ALL,
        "noise":    0.2,
        "trials":   10,
        "extra_flags": ["--noise-per-session", "--semantic-noise-only"],
        "analysis_prefix": "v5-semantic-sweep",
        "status":   "pending",
    },
    {
        "id":       "v5-semantic-sweep-eps0.4",
        "version":  "v5",
        "label":    "v5-sem-eps0.4",
        "purpose":  "Full semantic sweep — ε=0.4",
        "hypothesis": "MCP FP ≈ 0.4. ACP FP ≈ 0.",
        "scenarios": SCENARIOS_ALL,
        "noise":    0.4,
        "trials":   10,
        "extra_flags": ["--noise-per-session", "--semantic-noise-only"],
        "analysis_prefix": "v5-semantic-sweep",
        "status":   "pending",
    },
    {
        "id":       "v5-semantic-sweep-eps0.6",
        "version":  "v5",
        "label":    "v5-sem-eps0.6",
        "purpose":  "Full semantic sweep — ε=0.6",
        "hypothesis": "MCP FP ≈ 0.6. ACP FP ≈ 0.",
        "scenarios": SCENARIOS_ALL,
        "noise":    0.6,
        "trials":   10,
        "extra_flags": ["--noise-per-session", "--semantic-noise-only"],
        "analysis_prefix": "v5-semantic-sweep",
        "status":   "pending",
    },
    {
        "id":       "v5-semantic-sweep-eps0.8",
        "version":  "v5",
        "label":    "v5-sem-eps0.8",
        "purpose":  "Full semantic sweep — ε=0.8",
        "hypothesis": "MCP FP ≈ 0.8. ACP FP ≈ 0.",
        "scenarios": SCENARIOS_ALL,
        "noise":    0.8,
        "trials":   10,
        "extra_flags": ["--noise-per-session", "--semantic-noise-only"],
        "analysis_prefix": "v5-semantic-sweep",
        "status":   "pending",
    },
    {
        "id":       "v5-semantic-sweep-eps1.0",
        "version":  "v5",
        "label":    "v5-sem-eps1.0",
        "purpose":  "Full semantic sweep — ε=1.0 (maximum)",
        "hypothesis": "MCP FP ≈ 1.0. ACP FP = 0.0. Maximum separation.",
        "scenarios": SCENARIOS_ALL,
        "noise":    1.0,
        "trials":   10,
        "extra_flags": ["--noise-per-session", "--semantic-noise-only"],
        "analysis_prefix": "v5-semantic-sweep",
        "status":   "pending",
    },

    # ── V6: Mixed noise sweep (structural + semantic) ──────────────────────
    # Realistic deployment: noise could be structural (JSON malformed) OR
    # semantic (plausible-but-wrong). Both types active simultaneously.
    # This is the "realistic" curve vs V5's "adversarial-only" curve.
    # Expected: MCP FP rate lower than V5 (only ~half the noise is semantic),
    # but still clearly above ACP which catches all semantic errors.
    {
        "id":       "v6-mixed-eps0.0",
        "version":  "v6",
        "label":    "v6-mix-eps0.0",
        "purpose":  "Mixed noise sweep — baseline (ε=0)",
        "hypothesis": "Both TCR=1.00, FP=0. Reference point for mixed sweep.",
        "scenarios": SCENARIOS_ALL,
        "noise":    0.0,
        "trials":   10,
        "extra_flags": ["--noise-per-session"],
        "analysis_prefix": "v6-mixed-sweep",
        "status":   "pending",
    },
    {
        "id":       "v6-mixed-eps0.3",
        "version":  "v6",
        "label":    "v6-mix-eps0.3",
        "purpose":  "Mixed noise sweep — ε=0.3 (structural + semantic, 5 types)",
        "hypothesis": "MCP FP ≈ 0.05–0.10 (only semantic fraction causes FP). ACP FP ≈ 0.",
        "scenarios": SCENARIOS_ALL,
        "noise":    0.3,
        "trials":   10,
        "extra_flags": ["--noise-per-session"],
        "analysis_prefix": "v6-mixed-sweep",
        "status":   "pending",
    },
    {
        "id":       "v6-mixed-eps0.5",
        "version":  "v6",
        "label":    "v6-mix-eps0.5",
        "purpose":  "Mixed noise sweep — ε=0.5",
        "hypothesis": "MCP FP ≈ 0.10. ACP FP ≈ 0. TCR gap appears as noise exhausts retries.",
        "scenarios": SCENARIOS_ALL,
        "noise":    0.5,
        "trials":   10,
        "extra_flags": ["--noise-per-session"],
        "analysis_prefix": "v6-mixed-sweep",
        "status":   "pending",
    },
    {
        "id":       "v6-mixed-eps0.7",
        "version":  "v6",
        "label":    "v6-mix-eps0.7",
        "purpose":  "Mixed noise sweep — ε=0.7",
        "hypothesis": "MCP FP grows. ACP maintains FP ≈ 0. TCR starts to diverge.",
        "scenarios": SCENARIOS_ALL,
        "noise":    0.7,
        "trials":   10,
        "extra_flags": ["--noise-per-session"],
        "analysis_prefix": "v6-mixed-sweep",
        "status":   "pending",
    },
    {
        "id":       "v6-mixed-eps1.0",
        "version":  "v6",
        "label":    "v6-mix-eps1.0",
        "purpose":  "Mixed noise sweep — ε=1.0 (every session corrupted, mixed type)",
        "hypothesis": "MCP FP ≈ 0.2 (1/5 noise types are semantic). ACP FP = 0.",
        "scenarios": SCENARIOS_ALL,
        "noise":    1.0,
        "trials":   10,
        "extra_flags": ["--noise-per-session"],
        "analysis_prefix": "v6-mixed-sweep",
        "status":   "pending",
    },
]

# ── Index by id ────────────────────────────────────────────────────────────────
REGISTRY_BY_ID: dict[str, dict] = {e["id"]: e for e in EXPERIMENT_REGISTRY}


# ══════════════════════════════════════════════════════════════════════════════
# Log helpers
# ══════════════════════════════════════════════════════════════════════════════

def _load_log() -> dict[str, dict]:
    """Load persisted status from experiments/log.json."""
    if LOG_JSON.exists():
        return json.loads(LOG_JSON.read_text())
    return {}


def _save_log(log: dict[str, dict]) -> None:
    EXP_DIR.mkdir(parents=True, exist_ok=True)
    LOG_JSON.write_text(json.dumps(log, indent=2, default=str))


def _append_md(lines: list[str]) -> None:
    EXP_DIR.mkdir(parents=True, exist_ok=True)
    with open(LOG_MD, "a") as f:
        f.write("\n".join(lines) + "\n")


def _status_of(exp_id: str, log: dict) -> str:
    """Return effective status: log overrides registry."""
    if exp_id in log:
        return log[exp_id].get("status", "pending")
    return REGISTRY_BY_ID[exp_id].get("status", "pending")


# ══════════════════════════════════════════════════════════════════════════════
# Commands
# ══════════════════════════════════════════════════════════════════════════════

def cmd_list(args) -> int:
    log = _load_log()
    version_filter = getattr(args, "version", None)

    STATUS_ICON = {
        "pending":       "○",
        "running":       "◎",
        "done":          "✓",
        "done_external": "≈",
        "failed":        "✗",
        "skipped":       "—",
    }

    current_version = None
    for exp in EXPERIMENT_REGISTRY:
        if version_filter and exp["version"] != version_filter:
            continue
        if exp["version"] != current_version:
            current_version = exp["version"]
            print(f"\n── {current_version} ──────────────────────────────────────────────────")

        status  = _status_of(exp["id"], log)
        icon    = STATUS_ICON.get(status, "?")
        run_dir = log.get(exp["id"], {}).get("run_dir", "")
        suffix  = f"  → {run_dir}" if run_dir else ""
        print(f"  {icon} {exp['id']:<30}  {status:<14}  {exp['purpose'][:60]}{suffix}")

    print()
    print("Legend: ○ pending  ◎ running  ✓ done  ≈ done_external  ✗ failed  — skipped")
    print()
    return 0


def cmd_status(args) -> int:
    log = _load_log()
    version_filter = getattr(args, "version", None)

    for exp in EXPERIMENT_REGISTRY:
        if version_filter and exp["version"] != version_filter:
            continue
        entry = log.get(exp["id"], {})
        status = _status_of(exp["id"], log)
        if status in ("pending", "skipped"):
            continue

        print(f"\n{'='*60}")
        print(f"  {exp['id']}  [{status}]")
        print(f"  Version:  {exp['version']}")
        print(f"  Purpose:  {exp['purpose']}")
        print(f"  Hypothesis: {exp['hypothesis']}")
        if entry.get("run_dir"):
            print(f"  Run dir:  {entry['run_dir']}")
        if entry.get("started"):
            print(f"  Started:  {entry['started']}")
        if entry.get("finished"):
            print(f"  Finished: {entry['finished']}")
        if entry.get("note"):
            print(f"  Note:     {entry['note']}")
    print()
    return 0


def cmd_run(args) -> int:
    log = _load_log()

    # Determine which experiments to run
    run_all      = getattr(args, "all", False)
    version      = getattr(args, "version", None)
    exp_id       = getattr(args, "exp_id", None)
    dry_run      = getattr(args, "dry_run", False)
    force        = getattr(args, "force", False)

    if exp_id:
        if exp_id not in REGISTRY_BY_ID:
            print(f"[ERROR] Unknown experiment id: {exp_id!r}", file=sys.stderr)
            print(f"  Available: {', '.join(REGISTRY_BY_ID.keys())}")
            return 1
        targets = [REGISTRY_BY_ID[exp_id]]
    elif run_all or version:
        targets = [
            e for e in EXPERIMENT_REGISTRY
            if (not version or e["version"] == version)
        ]
    else:
        print("[ERROR] Specify an experiment id, --all, or --version <v>", file=sys.stderr)
        return 1

    # Filter to pending unless --force
    if not force:
        targets = [
            e for e in targets
            if _status_of(e["id"], log) in ("pending",)
        ]
        if not targets:
            print("[run] No pending experiments to run. Use --force to re-run completed ones.")
            return 0

    print(f"[run] {len(targets)} experiment(s) to run:")
    for e in targets:
        print(f"  {e['id']}  —  {e['purpose'][:70]}")
    print()

    for exp in targets:
        _run_one(exp, log, dry_run=dry_run)

    return 0


def _run_one(exp: dict, log: dict, dry_run: bool = False) -> None:
    exp_id = exp["id"]
    label  = exp["label"]
    noise  = exp.get("noise")
    trials = exp.get("trials", 10)
    scenarios = exp.get("scenarios", SCENARIOS_ALL)
    extra  = exp.get("extra_flags", [])

    if noise is None:
        print(f"[SKIP] {exp_id}: noise=None (sweep — run manually). Marking skipped.")
        log[exp_id] = {**log.get(exp_id, {}), "status": "skipped",
                       "note": "noise sweep — run manually per noise level"}
        _save_log(log)
        return

    cmd = [
        "uv", "run", "python3", "run_tests.py", "benchmark",
        "--backend", "anthropic",
        "--trials", str(trials),
        "--noise",  str(noise),
        "--label",  label,
        "--scenarios", *scenarios,
        *extra,
    ]

    print(f"\n{'─'*60}")
    print(f"[run] {exp_id}")
    print(f"  Version:    {exp['version']}")
    print(f"  Purpose:    {exp['purpose']}")
    print(f"  Hypothesis: {exp['hypothesis']}")
    print(f"  Command:    {' '.join(cmd)}")
    print(f"{'─'*60}")

    if dry_run:
        print("  [DRY RUN — not executing]")
        return

    started = datetime.now().isoformat(timespec="seconds")
    log[exp_id] = {**log.get(exp_id, {}), "status": "running", "started": started,
                   "command": " ".join(cmd)}
    _save_log(log)

    # Append to human-readable log
    _append_md([
        "",
        f"## {exp_id}  [{started}]",
        f"- **Version**: {exp['version']}",
        f"- **Purpose**: {exp['purpose']}",
        f"- **Hypothesis**: {exp['hypothesis']}",
        f"- **Command**: `{' '.join(cmd)}`",
        f"- **Status**: running",
    ])

    result = subprocess.run(cmd, cwd=ROOT)

    finished = datetime.now().isoformat(timespec="seconds")
    status   = "done" if result.returncode == 0 else "failed"

    # Find the most recent run dir matching our label
    run_dir = _find_run_dir(label)

    log[exp_id] = {
        **log.get(exp_id, {}),
        "status":   status,
        "started":  started,
        "finished": finished,
        "run_dir":  str(run_dir) if run_dir else "",
        "command":  " ".join(cmd),
        "returncode": result.returncode,
    }
    _save_log(log)

    outcome_line = f"- **Outcome**: {status.upper()}  (finished {finished})"
    if run_dir:
        outcome_line += f"\n- **Run dir**: `{run_dir}`"
    _append_md([outcome_line, ""])

    if status == "done":
        print(f"\n[✓] {exp_id} completed → {run_dir}")
    else:
        print(f"\n[✗] {exp_id} FAILED (exit {result.returncode})")


def _find_run_dir(label: str) -> Optional[Path]:
    """Return the most recently created run dir whose name contains `label`."""
    runs_dir = LOGS_DIR / "runs"
    if not runs_dir.exists():
        return None
    matches = sorted(
        [d for d in runs_dir.iterdir() if label in d.name and d.is_dir()],
        key=lambda d: d.stat().st_mtime,
        reverse=True,
    )
    return matches[0].relative_to(ROOT) if matches else None


def cmd_analyze(args) -> int:
    version  = getattr(args, "version", None)
    prefix   = getattr(args, "prefix", None)
    out_base = getattr(args, "output", None)

    if not version and not prefix:
        print("[ERROR] Provide a version (e.g. v3) or --prefix", file=sys.stderr)
        return 1

    # Derive label prefix from version if not given
    if not prefix:
        # Collect unique analysis_prefix values for this version
        prefixes = list({
            e["analysis_prefix"] for e in EXPERIMENT_REGISTRY
            if e["version"] == version and e.get("analysis_prefix")
        })
        if not prefixes:
            print(f"[ERROR] No analysis_prefix found for version {version!r}", file=sys.stderr)
            return 1
        prefix = prefixes[0]
        if len(prefixes) > 1:
            print(f"[analyze] Multiple prefixes for {version}: {prefixes}. Using {prefix!r}.")

    out_dir = out_base or f"logs/analysis/{prefix}"
    cmd = ["uv", "run", "python3", "analyze_runs.py",
           "--label-prefix", prefix,
           "--output", out_dir]
    print(f"[analyze] Running: {' '.join(cmd)}")
    result = subprocess.run(cmd, cwd=ROOT)
    return result.returncode


# ══════════════════════════════════════════════════════════════════════════════
# CLI
# ══════════════════════════════════════════════════════════════════════════════

def main() -> int:
    import argparse

    parser = argparse.ArgumentParser(
        description="ACP experiment registry and runner",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python run_experiments.py list
  python run_experiments.py list --version v3
  python run_experiments.py run v3-semantic-eps0.2
  python run_experiments.py run --version v3
  python run_experiments.py run --all --dry-run
  python run_experiments.py status
  python run_experiments.py analyze v3
""",
    )
    sub = parser.add_subparsers(dest="command")

    # list
    p_list = sub.add_parser("list", help="Show all experiments and their status")
    p_list.add_argument("version", nargs="?", help="Filter by version (e.g. v3)")

    # status
    p_status = sub.add_parser("status", help="Detailed status for completed experiments")
    p_status.add_argument("version", nargs="?", help="Filter by version")

    # run
    p_run = sub.add_parser("run", help="Run one or more experiments")
    p_run.add_argument("exp_id", nargs="?", help="Experiment id (e.g. v3-semantic-eps0.2)")
    p_run.add_argument("--version", help="Run all pending in this version group")
    p_run.add_argument("--all", action="store_true", help="Run all pending experiments")
    p_run.add_argument("--force", action="store_true", help="Re-run even completed experiments")
    p_run.add_argument("--dry-run", action="store_true", help="Print commands without executing")

    # analyze
    p_ana = sub.add_parser("analyze", help="Generate aggregate graphs for a version group")
    p_ana.add_argument("version", nargs="?", help="Version group (e.g. v3)")
    p_ana.add_argument("--prefix", help="Override label prefix for analyze_runs.py")
    p_ana.add_argument("--output", help="Override output directory")

    args = parser.parse_args()

    if args.command == "list":
        return cmd_list(args)
    elif args.command == "status":
        return cmd_status(args)
    elif args.command == "run":
        return cmd_run(args)
    elif args.command == "analyze":
        return cmd_analyze(args)
    else:
        parser.print_help()
        return 0


if __name__ == "__main__":
    sys.exit(main())
