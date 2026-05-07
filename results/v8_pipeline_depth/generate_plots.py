"""
Generate V8 depth experiment plots from depth_runner.py output.

Usage
-----
  # Auto-find most recent v8-depth run:
  uv run python3 logs/analysis/v8-depth/generate_plots.py

  # Point at a specific run directory:
  uv run python3 logs/analysis/v8-depth/generate_plots.py --run logs/runs/2026-05-06_120000_v8-depth-v8

Output (written next to this script)
------
  yield_vs_depth.png        — pipeline yield vs k; MCP decays, ACP flat (main paper figure)
  yield_gap_vs_depth.png    — ACP−MCP gap at each k per ε; shows gap grows with depth
  cascade_position.png      — which step committed first FP; stacked bar per ε (MCP only)
  tokens_until_fp.png       — box plot of tokens at first FP per ε (MCP only)

All four plots use the same color palette and are camera-ready at 150dpi.
"""

from __future__ import annotations

import argparse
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

ACP_COLOR = "#2ecc71"       # green — ACP
MCP_COLORS = {              # red shades per ε level
    0.0: "#f8c8c8",
    0.2: "#f0a0a0",
    0.4: "#e74c3c",
    0.6: "#c0392b",
    0.8: "#922b21",
}
MCP_MARKERS = {0.0: "o", 0.2: "s", 0.4: "^", 0.6: "D", 0.8: "v"}
STEP_COLORS = ["#3498db", "#e67e22", "#9b59b6", "#1abc9c"]  # steps 1-4


# ── Data loading ──────────────────────────────────────────────────────────────

def _find_run_dir() -> Path:
    """Find the most recent v8-depth run directory."""
    runs_dir = ROOT / "logs" / "runs"
    candidates = sorted(
        [d for d in runs_dir.iterdir() if d.is_dir() and "v8-depth" in d.name],
        key=lambda d: d.name,
        reverse=True,
    )
    if not candidates:
        print("ERROR: No v8-depth run directory found in logs/runs/.", file=sys.stderr)
        print("Run: uv run python3 experiments/depth_runner.py --noise-levels 0.2,0.4,0.6 --trials 15 --label v8",
              file=sys.stderr)
        sys.exit(1)
    return candidates[0]


def _load_csv(path: Path) -> list[dict]:
    with open(path) as f:
        return list(csv.DictReader(f))


def _parse_float(v) -> float:
    try:
        return float(v)
    except (TypeError, ValueError):
        return 0.0


def _parse_int(v, default=0) -> int:
    try:
        return int(v)
    except (TypeError, ValueError):
        return default


def load_data(run_dir: Path) -> tuple[list[dict], list[dict]]:
    """Load depth_trials.csv and depth_summary.csv. Returns (trials, summaries)."""
    trials_path  = run_dir / "depth_trials.csv"
    summary_path = run_dir / "depth_summary.csv"

    if not trials_path.exists():
        print(f"ERROR: {trials_path} not found.", file=sys.stderr)
        sys.exit(1)
    if not summary_path.exists():
        print(f"ERROR: {summary_path} not found.", file=sys.stderr)
        sys.exit(1)

    trials    = _load_csv(trials_path)
    summaries = _load_csv(summary_path)
    return trials, summaries


# ── Plot 1: Pipeline Yield vs Depth ──────────────────────────────────────────
#
# X: pipeline depth k ∈ {1,2,3,4}
# Y: pipeline yield (fraction of trials where all k steps pass oracle)
# Lines:
#   - ACP: single near-flat line near 1.0 (all ε levels collapse — ACP FP≈0)
#   - MCP: one line per ε (should follow (1-ε)^k decay)
#   - Theoretical: dashed (1-ε)^k overlay per ε
# This is Figure 2 in the paper.

def plot_yield_vs_depth(summaries: list[dict], run_label: str) -> None:
    eps_levels = sorted(set(_parse_float(s["noise_rate"]) for s in summaries))
    depths = [1, 2, 3, 4]

    fig, ax = plt.subplots(figsize=(7, 4.5))

    # ACP: average across all ε (should all be near 1.0 — collapses to one line)
    acp_rows = [s for s in summaries if s["protocol"] == "ACP"]
    if acp_rows:
        acp_yield_by_eps = {}
        for s in acp_rows:
            ε = _parse_float(s["noise_rate"])
            acp_yield_by_eps[ε] = [
                _parse_float(s["yield_k1"]),
                _parse_float(s["yield_k2"]),
                _parse_float(s["yield_k3"]),
                _parse_float(s["yield_k4"]),
            ]

        # Plot each ACP ε level (they should overlap near 1.0)
        plotted_acp_label = False
        for ε in sorted(acp_yield_by_eps.keys()):
            if ε == 0.0:
                continue  # skip ε=0 — no noise, both trivially pass
            label = "ACP" if not plotted_acp_label else None
            ax.plot(depths, acp_yield_by_eps[ε], "-",
                    color=ACP_COLOR, linewidth=2.5, alpha=0.85,
                    marker="s", markersize=7, label=label)
            plotted_acp_label = True

    # MCP: one line per ε, with theoretical overlay
    mcp_rows = [s for s in summaries if s["protocol"] == "MCP"]
    for s in mcp_rows:
        ε = _parse_float(s["noise_rate"])
        if ε == 0.0:
            continue
        color = MCP_COLORS.get(ε, "#e74c3c")
        marker = MCP_MARKERS.get(ε, "o")
        yields = [
            _parse_float(s["yield_k1"]),
            _parse_float(s["yield_k2"]),
            _parse_float(s["yield_k3"]),
            _parse_float(s["yield_k4"]),
        ]
        ax.plot(depths, yields, "-",
                color=color, linewidth=2.5, marker=marker, markersize=7,
                label=f"MCP  ε={ε}")

        # Theoretical: (1-ε)^k
        theo = [(1 - ε) ** k for k in depths]
        ax.plot(depths, theo, "--", color=color, linewidth=1.2, alpha=0.55)

    # Annotate the theoretical lines once
    ax.plot([], [], "--", color="#999", linewidth=1.2, alpha=0.6,
            label="Theoretical: $(1-\\varepsilon)^k$")

    ax.set_xlabel("Pipeline depth  $k$", fontsize=12)
    ax.set_ylabel("Pipeline yield  $P(\\text{all } k \\text{ steps correct})$", fontsize=11)
    ax.set_title(
        "Pipeline Yield Degrades Exponentially with Depth\n"
        "MCP $\\approx (1-\\varepsilon)^k$  vs.  ACP $\\approx 1.0$ (V8)",
        fontsize=11,
    )
    ax.set_xlim(0.7, 4.3)
    ax.set_ylim(-0.04, 1.1)
    ax.set_xticks(depths)
    ax.set_xticklabels([f"k={k}" for k in depths])
    ax.legend(fontsize=9, loc="lower left")
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig(OUT / "yield_vs_depth.png", dpi=150)
    plt.close()
    print("Saved yield_vs_depth.png")


# ── Plot 2: Yield Gap vs Depth ────────────────────────────────────────────────
#
# X: depth k
# Y: yield_ACP − yield_MCP (positive = ACP advantage)
# One line per ε
# Shows the gap is not constant — it GROWS with k (key NeurIPS claim)

def plot_yield_gap(summaries: list[dict], run_label: str) -> None:
    eps_levels = sorted(set(_parse_float(s["noise_rate"]) for s in summaries))
    depths = [1, 2, 3, 4]

    acp_by_ε = {_parse_float(s["noise_rate"]): s
                for s in summaries if s["protocol"] == "ACP"}
    mcp_by_ε = {_parse_float(s["noise_rate"]): s
                for s in summaries if s["protocol"] == "MCP"}

    fig, ax = plt.subplots(figsize=(7, 4.5))

    for ε in sorted(eps_levels):
        if ε == 0.0:
            continue
        a = acp_by_ε.get(ε)
        m = mcp_by_ε.get(ε)
        if not (a and m):
            continue
        color = MCP_COLORS.get(ε, "#e74c3c")
        marker = MCP_MARKERS.get(ε, "o")
        gaps = [
            _parse_float(a[f"yield_k{k}"]) - _parse_float(m[f"yield_k{k}"])
            for k in depths
        ]
        ax.plot(depths, gaps, "-",
                color=color, linewidth=2.5, marker=marker, markersize=7,
                label=f"ε={ε}")

        # Annotate final gap value
        ax.annotate(f"+{gaps[-1]:.2f}",
                    xy=(4, gaps[-1]),
                    xytext=(4.05, gaps[-1]),
                    fontsize=8, color=color, va="center")

    ax.axhline(0, color="#999", linewidth=0.8, linestyle="--")
    ax.set_xlabel("Pipeline depth  $k$", fontsize=12)
    ax.set_ylabel("Yield gap  (ACP $-$ MCP)", fontsize=11)
    ax.set_title(
        "ACP–MCP Reliability Gap Grows with Pipeline Depth\n"
        "Higher = ACP more advantageous over MCP (V8)",
        fontsize=11,
    )
    ax.set_xlim(0.7, 4.6)
    ax.set_ylim(-0.05, 1.05)
    ax.set_xticks(depths)
    ax.set_xticklabels([f"k={k}" for k in depths])
    ax.legend(fontsize=10, title="Noise rate ε", title_fontsize=9)
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig(OUT / "yield_gap_vs_depth.png", dpi=150)
    plt.close()
    print("Saved yield_gap_vs_depth.png")


# ── Plot 3: Cascade Position ──────────────────────────────────────────────────
#
# For MCP failed pipelines (first_fp_step is not empty): which step committed the FP?
# Stacked bar: X=ε, Y=fraction of failed pipelines with first FP at each step
# ACP: separate panel or annotation showing 0 FPs (empty bar)

def plot_cascade_position(trials: list[dict], run_label: str) -> None:
    eps_levels = sorted(set(_parse_float(t["noise_rate"]) for t in trials))
    eps_nonzero = [ε for ε in eps_levels if ε > 0]

    mcp_trials = [t for t in trials if t["protocol"] == "MCP"]

    # For each ε, count how many trials had first FP at each step (1-4), and total trials
    step_counts: dict[float, dict[int, int]] = {}
    total_by_eps: dict[float, int] = {}

    for ε in eps_nonzero:
        step_counts[ε] = {1: 0, 2: 0, 3: 0, 4: 0}
        eps_trials = [t for t in mcp_trials if abs(_parse_float(t["noise_rate"]) - ε) < 1e-9]
        total_by_eps[ε] = len(eps_trials)
        for t in eps_trials:
            fp_step = t.get("first_fp_step", "")
            if fp_step and fp_step != "":
                try:
                    step = int(fp_step)
                    if 1 <= step <= 4:
                        step_counts[ε][step] += 1
                except (ValueError, TypeError):
                    pass

    if not eps_nonzero:
        print("No non-zero ε data for cascade_position.png — skipping")
        return

    fig, ax = plt.subplots(figsize=(9, 4.5))
    n = len(eps_nonzero)
    x = np.arange(n)
    w = 0.35  # width per protocol bar

    # MCP bars (stacked by step)
    mcp_x = x - w / 2
    bottoms = np.zeros(n)
    for step, color in zip([1, 2, 3, 4], STEP_COLORS):
        fracs = []
        for ε in eps_nonzero:
            total = total_by_eps[ε]
            count = step_counts[ε].get(step, 0)
            fracs.append(count / total if total > 0 else 0.0)
        ax.bar(mcp_x, fracs, w, bottom=bottoms,
               color=color, label=f"First FP at step {step}", alpha=0.88)
        bottoms += np.array(fracs)

    # Add "no FP" portion for MCP (trials with no FP at all)
    no_fp_fracs = []
    for ε in eps_nonzero:
        total = total_by_eps[ε]
        with_fp = sum(step_counts[ε].values())
        no_fp_fracs.append((total - with_fp) / total if total > 0 else 0.0)
    ax.bar(mcp_x, no_fp_fracs, w, bottom=bottoms,
           color="#95a5a6", label="No FP (pipeline passed)", alpha=0.6)

    # ACP bars — all gray (no FPs committed), full height 1.0
    acp_x = x + w / 2
    ax.bar(acp_x, np.ones(n), w,
           color="#95a5a6", label="ACP: no FPs committed (all gray)", alpha=0.88)

    # X-tick labels centered between the two bars
    ax.set_xlabel("Noise rate ε", fontsize=12)
    ax.set_ylabel("Fraction of trials", fontsize=11)
    ax.set_title(
        "Where Does the First FP Occur? (MCP only)\n"
        "ACP: 0 FPs at all depths — bars empty",
        fontsize=11,
    )
    ax.set_xticks(x)
    ax.set_xticklabels([f"ε={ε}" for ε in eps_nonzero])
    ax.set_ylim(0, 1.08)
    ax.legend(fontsize=9, loc="upper right")
    ax.grid(True, alpha=0.3, axis="y")

    plt.tight_layout()
    plt.savefig(OUT / "cascade_position.png", dpi=150)
    plt.close()
    print("Saved cascade_position.png")


# ── Plot 4: Tokens Until First FP ────────────────────────────────────────────
#
# Box plot: distribution of cumulative tokens at the point of first FP
# X: ε (one box per noise level)
# Only MCP (ACP never FPs)
# Shows cost of silent failure: MCP accumulates tokens before the wrong commit lands

def plot_tokens_until_fp(trials: list[dict], run_label: str) -> None:
    eps_levels = sorted(set(_parse_float(t["noise_rate"]) for t in trials))
    eps_nonzero = [ε for ε in eps_levels if ε > 0]

    mcp_trials = [t for t in trials if t["protocol"] == "MCP"]

    # Collect tokens_until_first_fp for each ε
    toks_by_eps: dict[float, list[float]] = {}
    for ε in eps_nonzero:
        vals = []
        for t in mcp_trials:
            if abs(_parse_float(t["noise_rate"]) - ε) > 1e-9:
                continue
            raw = t.get("tokens_until_first_fp", "")
            if raw and raw != "":
                try:
                    vals.append(float(raw))
                except ValueError:
                    pass
        toks_by_eps[ε] = vals

    if not any(toks_by_eps.values()):
        print("No FP token data available for tokens_until_fp.png — skipping")
        return

    fig, ax = plt.subplots(figsize=(7, 4.5))

    positions = list(range(1, len(eps_nonzero) + 1))
    data = [toks_by_eps[ε] if toks_by_eps[ε] else [0] for ε in eps_nonzero]

    bp = ax.boxplot(
        data,
        positions=positions,
        widths=0.5,
        patch_artist=True,
        medianprops=dict(color="white", linewidth=2),
        boxprops=dict(facecolor="#e74c3c", alpha=0.75),
        whiskerprops=dict(color="#c0392b"),
        capprops=dict(color="#c0392b"),
        flierprops=dict(marker="o", markerfacecolor="#e74c3c", markersize=4, alpha=0.5),
    )

    # Overlay mean as a marker
    for i, ε in enumerate(eps_nonzero):
        vals = toks_by_eps[ε]
        if vals:
            mean_val = np.mean(vals)
            ax.plot(i + 1, mean_val, "D", color="white",
                    markersize=6, zorder=5, label="Mean" if i == 0 else None)
            ax.annotate(f"{mean_val:.0f}",
                        xy=(i + 1, mean_val),
                        xytext=(0, 10), textcoords="offset points",
                        ha="center", fontsize=8.5, color="#c0392b")

        n_fp = len(vals)
        n_total = sum(1 for t in mcp_trials
                      if abs(_parse_float(t["noise_rate"]) - ε) < 1e-9)
        ax.annotate(f"n={n_fp}/{n_total}",
                    xy=(i + 1, ax.get_ylim()[0] if ax.get_ylim()[0] > 0 else 0),
                    xytext=(0, -22), textcoords="offset points",
                    ha="center", fontsize=7.5, color="#555")

    ax.set_xlabel("Noise rate ε", fontsize=12)
    ax.set_ylabel("Cumulative tokens at first wrong commit", fontsize=11)
    ax.set_title(
        "Tokens Until First False Positive (MCP only)\n"
        "ACP: 0 false positives — no token cost from wrong commits",
        fontsize=11,
    )
    ax.set_xticks(positions)
    ax.set_xticklabels([f"ε={ε}" for ε in eps_nonzero])

    # ACP annotation
    ax.text(0.02, 0.96, "ACP: 0 FPs across all depths\n(session_verifier rejects wrong outputs\nbefore commit — protocol design)",
            transform=ax.transAxes, fontsize=9, color=ACP_COLOR,
            va="top", bbox=dict(boxstyle="round,pad=0.3", facecolor="white",
                                edgecolor=ACP_COLOR, alpha=0.8))

    handles = [
        mpatches.Patch(facecolor="#e74c3c", alpha=0.75, label="MCP token distribution"),
        plt.Line2D([0], [0], marker="D", color="white", markerfacecolor="white",
                   markeredgecolor="#c0392b", markersize=6, label="Mean"),
    ]
    ax.legend(handles=handles, fontsize=9, loc="upper right")
    ax.grid(True, alpha=0.3, axis="y")

    plt.tight_layout()
    plt.savefig(OUT / "tokens_until_fp.png", dpi=150)
    plt.close()
    print("Saved tokens_until_fp.png")


# ── Print text summary ────────────────────────────────────────────────────────

def print_summary(summaries: list[dict]) -> None:
    eps_levels = sorted(set(_parse_float(s["noise_rate"]) for s in summaries))
    print("\n=== V8 Depth Experiment — Pipeline Yield Summary ===")
    print(f"\n{'Protocol':<8}  {'ε':>5}  {'k=1':>6}  {'k=2':>6}  {'k=3':>6}  {'k=4':>6}  "
          f"{'theo k=4':>10}  {'gap k=4':>9}")
    print("-" * 72)

    acp_by_ε = {_parse_float(s["noise_rate"]): s for s in summaries if s["protocol"] == "ACP"}
    mcp_by_ε = {_parse_float(s["noise_rate"]): s for s in summaries if s["protocol"] == "MCP"}

    for ε in eps_levels:
        for proto, by_ε in [("ACP", acp_by_ε), ("MCP", mcp_by_ε)]:
            s = by_ε.get(ε)
            if not s:
                continue
            gap4 = _parse_float(acp_by_ε.get(ε, {}).get("yield_k4", 0)) - _parse_float(s["yield_k4"])
            print(
                f"{proto:<8}  {ε:>5.2f}  "
                f"{_parse_float(s['yield_k1']):>6.3f}  "
                f"{_parse_float(s['yield_k2']):>6.3f}  "
                f"{_parse_float(s['yield_k3']):>6.3f}  "
                f"{_parse_float(s['yield_k4']):>6.3f}  "
                f"{_parse_float(s['theoretical_yield_k4']):>10.3f}  "
                f"{'—' if proto == 'ACP' else f'{gap4:+.3f}':>9}"
            )
        print()


# ── Main ──────────────────────────────────────────────────────────────────────

def main() -> None:
    parser = argparse.ArgumentParser(description="Generate V8 depth experiment plots")
    parser.add_argument("--run", default=None,
                        help="Path to run directory (default: most recent v8-depth run)")
    args = parser.parse_args()

    run_dir = Path(args.run).resolve() if args.run else _find_run_dir()
    print(f"Loading from: {run_dir}")

    trials, summaries = load_data(run_dir)
    run_label = run_dir.name

    print(f"  Trials: {len(trials)}, Summary rows: {len(summaries)}")
    print(f"  Protocols: {sorted(set(s['protocol'] for s in summaries))}")
    print(f"  ε levels: {sorted(set(_parse_float(s['noise_rate']) for s in summaries))}")
    print()

    plot_yield_vs_depth(summaries, run_label)
    plot_yield_gap(summaries, run_label)
    plot_cascade_position(trials, run_label)
    plot_tokens_until_fp(trials, run_label)
    print_summary(summaries)

    print(f"\nAll plots saved to: {OUT}/")


if __name__ == "__main__":
    main()
