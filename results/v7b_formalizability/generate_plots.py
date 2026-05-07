"""
Generate V7b open-ended experiment plots.

Usage
-----
  uv run python3 logs/analysis/v7b/generate_plots.py

Output (written next to this script)
------
  tcr_comparison.png        — TCR by protocol × ε, V7b vs V5 baseline (main figure)
  outcome_breakdown.png     — TP/FP/Abort fractions at ε=0 per protocol × scenario
  token_overhead.png        — avg tokens per trial across protocol × verification mode

All plots are camera-ready at 150 dpi.

V5 baseline numbers (hardcoded from documented results):
  ACP + execution oracle: TCR ≈ 1.0 at all ε; FP = 0.000; avg_tokens ≈ 4.8× MCP
  MCP:                    TCR ≈ 1.0 at all ε; FP ≈ ε
  MCP avg_tokens:         ~335 (from V7b runs — same model, same backend)
"""

from __future__ import annotations

import csv
import sys
from collections import defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

ROOT = Path(__file__).parents[3]
OUT  = Path(__file__).parent

# ── Colors ────────────────────────────────────────────────────────────────────

ACP_ORACLE_COLOR  = "#2ecc71"   # green  — ACP with deterministic oracle (V5)
ACP_LLM_COLOR     = "#e67e22"   # orange — ACP with LLM-as-judge (V7b)
MCP_COLOR         = "#e74c3c"   # red    — MCP
MCP_LIGHT_COLOR   = "#f0a0a0"   # light red

TP_COLOR     = "#2ecc71"   # green   — correct commits
FP_COLOR     = "#e74c3c"   # red     — wrong commits (FP)
ABORT_COLOR  = "#95a5a6"   # gray    — aborted (no output)

# ── V5 hardcoded baselines ────────────────────────────────────────────────────
# From documented experimental results (V5 sweep, N=550 ACP + 550 MCP trials)

V5_ACP_TCR      = {0.0: 1.000, 0.2: 1.000, 0.4: 1.000, 0.6: 1.000}
V5_MCP_TCR      = {0.0: 1.000, 0.2: 1.000, 0.4: 1.000, 0.6: 1.000}  # TCR parity
V5_ACP_TOKENS   = 1609   # avg tokens per trial (ACP, from token_accounting)
V5_MCP_TOKENS   =  336   # avg tokens per trial (MCP baseline)


# ── Data loading ──────────────────────────────────────────────────────────────

def _load_csv(path: Path) -> list[dict]:
    with open(path) as f:
        return list(csv.DictReader(f))


def _pf(v, default=0.0) -> float:
    try:
        return float(v)
    except (TypeError, ValueError):
        return default


def _pi(v, default=0) -> int:
    try:
        return int(v)
    except (TypeError, ValueError):
        return default


def load_v7b_data() -> tuple[list[dict], list[dict]]:
    """Load all results_trials.csv and results_agg.csv from v7b run dirs."""
    runs_dir = ROOT / "logs" / "runs"
    if not runs_dir.exists():
        print("ERROR: logs/runs/ not found.", file=sys.stderr)
        sys.exit(1)

    v7b_dirs = sorted(
        [d for d in runs_dir.iterdir() if d.is_dir() and "v7b" in d.name]
    )
    if not v7b_dirs:
        print("ERROR: No v7b run directories found in logs/runs/.", file=sys.stderr)
        sys.exit(1)

    print(f"Found {len(v7b_dirs)} V7b run(s):")
    for d in v7b_dirs:
        print(f"  {d.name}")

    all_trials, all_agg = [], []
    for d in v7b_dirs:
        tp = d / "results_trials.csv"
        ap = d / "results_agg.csv"
        if tp.exists():
            all_trials.extend(_load_csv(tp))
        if ap.exists():
            all_agg.extend(_load_csv(ap))

    return all_trials, all_agg


def aggregate(agg_rows: list[dict]) -> dict:
    """
    Aggregate rows by (protocol, scenario, noise_rate).
    When multiple runs cover the same cell, average TCR, fp_rate, avg_tokens, avg_retries.
    Returns dict keyed by (protocol, scenario, noise_rate).
    """
    cells: dict[tuple, list[dict]] = defaultdict(list)
    for row in agg_rows:
        key = (row["protocol"], row["scenario"], _pf(row["noise_rate"]))
        cells[key].append(row)

    result = {}
    for key, rows in cells.items():
        n = len(rows)
        result[key] = {
            "tcr":         sum(_pf(r["tcr"])         for r in rows) / n,
            "fp_rate":     sum(_pf(r["fp_rate"])      for r in rows) / n,
            "avg_tokens":  sum(_pf(r["avg_tokens"])   for r in rows) / n,
            "avg_retries": sum(_pf(r["avg_retries"])  for r in rows) / n,
            "avg_seconds": sum(_pf(r["avg_seconds"])  for r in rows) / n,
            "tp":   sum(_pi(r["tp"])   for r in rows),
            "fp":   sum(_pi(r["fp"])   for r in rows),
            "fn":   sum(_pi(r["fn"])   for r in rows),
            "tn":   sum(_pi(r["tn"])   for r in rows),
            "num_trials": sum(_pi(r["num_trials"]) for r in rows),
        }
    return result


# ── Plot 1: TCR Comparison — V7b vs V5 ───────────────────────────────────────
#
# Main figure. Shows the reversal: MCP beats ACP on open-ended tasks.
# X: ε level (0.0, 0.4 from V7b runs; V5 at ε=0.0, 0.4 for context)
# Y: TCR (fraction of trials producing a correct committed output)
# Grouped bars: V5-ACP, V7b-ACP, V7b-MCP
# Horizontal reference: V5-MCP (flat at 1.0)

def plot_tcr_comparison(cells: dict) -> None:
    scenarios = sorted(set(k[1] for k in cells if k[0] == "ACP"))
    eps_levels = sorted(set(k[2] for k in cells))

    # Friendly scenario labels
    scenario_labels = {
        "v7b_docstring_generation":    "Docstring\nGeneration",
        "v7b_function_explanation":    "Function\nExplanation",
        "v7b_readability_refactoring": "Readability\nRefactoring",
        "v7b_sql_optimization":        "SQL\nOptimization",
    }

    fig, axes = plt.subplots(
        1, len(scenarios),
        figsize=(5 * len(scenarios), 5),
        sharey=True,
    )
    if len(scenarios) == 1:
        axes = [axes]

    for ax, scenario in zip(axes, scenarios):
        eps_present = sorted(e for e in eps_levels if
                             (("ACP", scenario, e) in cells or ("MCP", scenario, e) in cells))
        x = np.arange(len(eps_present))
        w = 0.25

        acp_v7b_tcr   = [cells.get(("ACP", scenario, e), {}).get("tcr", 0.0) for e in eps_present]
        mcp_v7b_tcr   = [cells.get(("MCP", scenario, e), {}).get("tcr", 0.0) for e in eps_present]
        acp_v5_tcr    = [V5_ACP_TCR.get(e, 1.0) for e in eps_present]

        ax.bar(x - w,     acp_v5_tcr,   w, color=ACP_ORACLE_COLOR, label="ACP + execution oracle (V5)", alpha=0.9)
        ax.bar(x,         acp_v7b_tcr,  w, color=ACP_LLM_COLOR,    label="ACP + LLM-as-judge (V7b)",   alpha=0.9)
        ax.bar(x + w,     mcp_v7b_tcr,  w, color=MCP_COLOR,        label="MCP (V7b)",                  alpha=0.9)

        # Annotate values on bars
        for i, (av, bv, cv) in enumerate(zip(acp_v5_tcr, acp_v7b_tcr, mcp_v7b_tcr)):
            for xpos, val in [(i - w, av), (i, bv), (i + w, cv)]:
                ax.text(xpos, val + 0.02, f"{val:.2f}", ha="center", fontsize=8.5, fontweight="bold")

        ax.set_title(scenario_labels.get(scenario, scenario), fontsize=11)
        ax.set_xticks(x)
        ax.set_xticklabels([f"ε={e}" for e in eps_present], fontsize=10)
        ax.set_ylim(0, 1.18)
        ax.set_ylabel("True Commit Rate (TCR)", fontsize=10)
        ax.grid(True, alpha=0.3, axis="y")

        # Highlight reversal: where MCP > ACP-LLM
        for i, (bv, cv) in enumerate(zip(acp_v7b_tcr, mcp_v7b_tcr)):
            if cv > bv + 0.05:
                ax.annotate("MCP wins", xy=(i + w, cv + 0.04), fontsize=7.5,
                            color=MCP_COLOR, ha="center", fontstyle="italic")

    # Shared legend
    handles = [
        mpatches.Patch(color=ACP_ORACLE_COLOR, label="ACP + execution oracle (V5)", alpha=0.9),
        mpatches.Patch(color=ACP_LLM_COLOR,    label="ACP + LLM-as-judge (V7b)",   alpha=0.9),
        mpatches.Patch(color=MCP_COLOR,         label="MCP (V7b)",                  alpha=0.9),
    ]
    fig.legend(handles=handles, loc="upper center", ncol=3, fontsize=9,
               bbox_to_anchor=(0.5, 1.02), framealpha=0.9)
    fig.suptitle(
        "TCR Reversal on Open-Ended Tasks\n"
        "MCP ≥ ACP when no tight execution oracle can be written",
        fontsize=12, y=1.07,
    )
    plt.tight_layout()
    plt.savefig(OUT / "tcr_comparison.png", dpi=150, bbox_inches="tight")
    plt.close()
    print("Saved tcr_comparison.png")


# ── Plot 2: Outcome Breakdown at ε=0 ─────────────────────────────────────────
#
# Stacked bar: TP / FP / Abort fractions per protocol × scenario.
# Shows WHY ACP fails at ε=0: LLM judge false-rejects (→ abort) and false-passes (→ FP).
# MCP: all TP, no aborts, no FPs at ε=0.

def plot_outcome_breakdown(cells: dict) -> None:
    eps_0 = 0.0
    protocols  = ["ACP", "MCP"]
    scenarios  = sorted(set(k[1] for k in cells if k[2] == eps_0))

    if not scenarios:
        print("No ε=0 data found — skipping outcome_breakdown.png")
        return

    scenario_labels = {
        "v7b_docstring_generation":    "Docstring",
        "v7b_function_explanation":    "Explanation",
        "v7b_readability_refactoring": "Refactoring",
        "v7b_sql_optimization":        "SQL Opt.",
    }

    labels, tp_fracs, fp_fracs, abort_fracs = [], [], [], []
    for scenario in scenarios:
        for protocol in protocols:
            key = (protocol, scenario, eps_0)
            if key not in cells:
                continue
            c = cells[key]
            n = c["num_trials"] or 1
            tp_f    = c["tp"] / n
            fp_f    = c["fp"] / n
            abort_f = (c["fn"] + c["tn"]) / n  # all non-commits
            labels.append(f"{protocol}\n{scenario_labels.get(scenario, scenario)}")
            tp_fracs.append(tp_f)
            fp_fracs.append(fp_f)
            abort_fracs.append(abort_f)

    if not labels:
        print("No data for outcome_breakdown.png — skipping")
        return

    x = np.arange(len(labels))
    w = 0.55

    fig, ax = plt.subplots(figsize=(max(6, 2.5 * len(labels)), 5))

    b1 = ax.bar(x, tp_fracs,    w, color=TP_COLOR,    label="Correct commit (TP)", alpha=0.9)
    b2 = ax.bar(x, fp_fracs,    w, bottom=tp_fracs,   color=FP_COLOR,    label="Wrong commit (FP)", alpha=0.9)
    b3 = ax.bar(x, abort_fracs, w,
                bottom=[t + f for t, f in zip(tp_fracs, fp_fracs)],
                color=ABORT_COLOR, label="Aborted — no output (FN/TN)", alpha=0.9)

    # Annotate fractions
    for i, (tp, fp, ab) in enumerate(zip(tp_fracs, fp_fracs, abort_fracs)):
        if tp > 0.05:
            ax.text(i, tp / 2,               f"{tp:.0%}", ha="center", va="center", fontsize=9, color="white", fontweight="bold")
        if fp > 0.05:
            ax.text(i, tp + fp / 2,          f"{fp:.0%}", ha="center", va="center", fontsize=9, color="white", fontweight="bold")
        if ab > 0.05:
            ax.text(i, tp + fp + ab / 2,     f"{ab:.0%}", ha="center", va="center", fontsize=9, color="white", fontweight="bold")

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=9)
    ax.set_ylim(0, 1.12)
    ax.set_ylabel("Fraction of trials", fontsize=11)
    ax.set_title(
        "Trial Outcome Breakdown at ε=0 (No Noise Injected)\n"
        "ACP's LLM verifier introduces failures even on correct outputs",
        fontsize=11,
    )
    ax.legend(fontsize=9, loc="upper right")
    ax.grid(True, alpha=0.3, axis="y")

    plt.tight_layout()
    plt.savefig(OUT / "outcome_breakdown.png", dpi=150)
    plt.close()
    print("Saved outcome_breakdown.png")


# ── Plot 3: Token Overhead ─────────────────────────────────────────────────────
#
# Bar chart: avg tokens per trial across protocol × verification mode.
# Three bars: MCP (baseline), ACP+oracle (V5), ACP+LLM-judge (V7b).
# Annotations: token ratio vs MCP.

def plot_token_overhead(cells: dict) -> None:
    # Aggregate V7b avg_tokens across all V7b ACP and MCP trials
    v7b_acp_tokens = [
        c["avg_tokens"] for k, c in cells.items() if k[0] == "ACP"
    ]
    v7b_mcp_tokens = [
        c["avg_tokens"] for k, c in cells.items() if k[0] == "MCP"
    ]

    if not v7b_acp_tokens:
        print("No token data — skipping token_overhead.png")
        return

    v7b_acp_mean = np.mean(v7b_acp_tokens)
    v7b_mcp_mean = np.mean(v7b_mcp_tokens)

    bars = {
        "MCP\n(V5/V7b)":            v7b_mcp_mean,
        "ACP + execution\noracle (V5)": V5_ACP_TOKENS,
        "ACP + LLM\nas-judge (V7b)": v7b_acp_mean,
    }
    colors = [MCP_COLOR, ACP_ORACLE_COLOR, ACP_LLM_COLOR]
    alphas = [0.9, 0.9, 0.9]

    fig, ax = plt.subplots(figsize=(7, 5))
    x = np.arange(len(bars))
    w = 0.5

    rects = ax.bar(x, list(bars.values()), w, color=colors, alpha=0.9)

    mcp_baseline = v7b_mcp_mean
    for i, (label, val) in enumerate(bars.items()):
        ratio = val / mcp_baseline
        ax.text(i, val + 150, f"{val:.0f} tok", ha="center", fontsize=9, fontweight="bold")
        ax.text(i, val + 600, f"({ratio:.1f}× MCP)", ha="center", fontsize=8.5,
                color="#555", fontstyle="italic")

    ax.set_xticks(x)
    ax.set_xticklabels(list(bars.keys()), fontsize=10)
    ax.set_ylabel("Avg tokens per trial", fontsize=11)
    ax.set_title(
        "Token Overhead by Protocol × Verification Mode\n"
        "ACP-LLM costs 5–7× more than ACP-oracle, with worse reliability",
        fontsize=11,
    )
    ax.set_ylim(0, max(bars.values()) * 1.25)
    ax.grid(True, alpha=0.3, axis="y")

    # Annotation: the cost-reliability paradox
    ax.annotate(
        "ACP-LLM: highest cost\nworst reliability",
        xy=(2, v7b_acp_mean), xytext=(1.4, v7b_acp_mean * 1.05),
        fontsize=8.5, color=ACP_LLM_COLOR,
        arrowprops=dict(arrowstyle="->", color=ACP_LLM_COLOR, lw=1),
    )

    plt.tight_layout()
    plt.savefig(OUT / "token_overhead.png", dpi=150)
    plt.close()
    print("Saved token_overhead.png")


# ── Summary table ─────────────────────────────────────────────────────────────

def print_summary(cells: dict) -> None:
    print("\n=== V7b Open-Ended — Summary ===")
    print(f"\n{'Protocol':<6}  {'Scenario':<30}  {'ε':>4}  {'TCR':>6}  {'FP%':>6}  {'Abort%':>7}  {'Retries':>7}  {'Tokens':>8}")
    print("-" * 85)
    for (proto, scenario, eps), c in sorted(cells.items()):
        n = c["num_trials"] or 1
        abort_pct = (c["fn"] + c["tn"]) / n
        print(
            f"{proto:<6}  {scenario:<30}  {eps:>4.1f}  "
            f"{c['tcr']:>6.3f}  {c['fp_rate']:>6.3f}  {abort_pct:>7.3f}  "
            f"{c['avg_retries']:>7.1f}  {c['avg_tokens']:>8.0f}"
        )


# ── Main ──────────────────────────────────────────────────────────────────────

def main() -> None:
    trials, agg = load_v7b_data()
    cells = aggregate(agg)

    print(f"\nLoaded {len(trials)} trial rows, {len(agg)} aggregate rows")
    print(f"Cells: {sorted(cells.keys())}\n")

    plot_tcr_comparison(cells)
    plot_outcome_breakdown(cells)
    plot_token_overhead(cells)
    print_summary(cells)

    print(f"\nAll plots saved to: {OUT}/")


if __name__ == "__main__":
    main()
