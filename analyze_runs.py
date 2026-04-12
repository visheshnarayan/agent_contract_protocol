"""
analyze_runs.py

Aggregate multiple benchmark runs and produce publication-quality figures.

Typical usage
-------------
  # After running sweep-eps0, sweep-eps0.1, sweep-eps0.2, sweep-eps0.3, sweep-eps0.5:
  python analyze_runs.py --label-prefix sweep-eps --output logs/analysis/sweep1

  # Aggregate specific run directories:
  python analyze_runs.py \\
    --runs logs/runs/2026-04-11_201442_sweep-eps0 \\
           logs/runs/2026-04-11_202000_sweep-eps0.1 \\
    --output logs/analysis/custom

Outputs (all saved to --output directory)
------------------------------------------
  aggregated.csv          — combined results_agg.csv rows from all selected runs
  resilience_curves.png   — TCR vs ε:  ACP vs MCP, per scenario + mean
  confusion_breakdown.png — TP/FP/FN/TN stacked bars vs ε, per protocol
  fp_rate.png             — FP rate vs ε  (key safety metric)
  token_efficiency.png    — avg tokens vs ε: ACP vs MCP
  precision_recall.png    — precision and recall vs ε
  report.md               — text summary of key findings
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional

import matplotlib
matplotlib.use("Agg")   # non-interactive backend — safe on headless servers
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np

try:
    import pandas as pd
    HAS_PANDAS = True
except ImportError:
    HAS_PANDAS = False

ROOT      = Path(__file__).parent
RUNS_DIR  = ROOT / "logs" / "runs"
ANAL_DIR  = ROOT / "logs" / "analysis"

# ── Colours consistent with ACP paper palette ─────────────────────────────────
ACP_COLOR = "#2563EB"    # blue
MCP_COLOR = "#DC2626"    # red
TP_COLOR  = "#16A34A"    # green
FP_COLOR  = "#DC2626"    # red
FN_COLOR  = "#D97706"    # amber
TN_COLOR  = "#6B7280"    # grey

MARKERS = {"ACP": "o", "MCP": "s"}
LINES   = {"ACP": "-", "MCP": "--"}


# ── Data loading ──────────────────────────────────────────────────────────────

def _load_csv_rows(path: Path) -> list[dict]:
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def _coerce(row: dict) -> dict:
    """Cast numeric strings in an aggregated CSV row."""
    floats = {
        "noise_rate", "tcr", "tcr_noise_hit", "tcr_noise_clean",
        "precision", "recall", "fp_rate",
        "avg_steps", "avg_retries", "avg_errors",
        "avg_tokens", "avg_execute_tokens", "avg_overhead_tokens",
        "avg_verify_count", "avg_seconds",
    }
    ints = {"num_trials", "tp", "fp", "fn", "tn", "noise_hit_count"}
    out = dict(row)
    for k in floats:
        try:
            out[k] = float(row[k]) if row.get(k) not in ("", None) else float("nan")
        except (ValueError, TypeError):
            out[k] = float("nan")
    for k in ints:
        try:
            out[k] = int(row[k]) if row.get(k) not in ("", None) else 0
        except (ValueError, TypeError):
            out[k] = 0
    return out


def discover_runs(label_prefix: Optional[str]) -> list[Path]:
    """Return all run directories whose name contains label_prefix, sorted by name."""
    if not RUNS_DIR.exists():
        return []
    runs = sorted(RUNS_DIR.iterdir())
    if label_prefix:
        runs = [r for r in runs if label_prefix in r.name]
    return [r for r in runs if (r / "results_agg.csv").exists()]


def load_runs(run_dirs: list[Path]) -> list[dict]:
    rows = []
    for d in run_dirs:
        agg = d / "results_agg.csv"
        if not agg.exists():
            print(f"  [WARN] No results_agg.csv in {d.name} — skipping")
            continue
        for row in _load_csv_rows(agg):
            rows.append(_coerce(row))
    return rows


# ── DataFrame helpers ─────────────────────────────────────────────────────────

def rows_to_df(rows: list[dict]):
    if not HAS_PANDAS:
        return rows   # fall back to list-of-dicts
    return pd.DataFrame(rows)


def _pivot(rows, metric: str, protocol: str) -> tuple[list[float], list[float]]:
    """
    Return (noise_levels, metric_values) sorted by noise for a given protocol.
    Works with both plain rows (list of dicts) and a pandas DataFrame.
    """
    if HAS_PANDAS and isinstance(rows, __import__("pandas").DataFrame):
        sub = rows[rows["protocol"] == protocol].sort_values("noise_rate")
        xs = sub.groupby("noise_rate")[metric].mean().index.tolist()
        ys = sub.groupby("noise_rate")[metric].mean().tolist()
        return xs, ys
    # plain list
    filtered = [r for r in rows if r["protocol"] == protocol]
    by_noise: dict[float, list] = {}
    for r in filtered:
        n = r["noise_rate"]
        by_noise.setdefault(n, []).append(r[metric])
    xs = sorted(by_noise)
    ys = [float(np.mean(by_noise[x])) for x in xs]
    return xs, ys


def _pivot_scenario(rows, metric: str, protocol: str, scenario: str) -> tuple[list[float], list[float]]:
    if HAS_PANDAS and isinstance(rows, __import__("pandas").DataFrame):
        sub = rows[(rows["protocol"] == protocol) & (rows["scenario"] == scenario)].sort_values("noise_rate")
        xs = sub["noise_rate"].tolist()
        ys = sub[metric].tolist()
        return xs, ys
    filtered = [r for r in rows if r["protocol"] == protocol and r["scenario"] == scenario]
    filtered.sort(key=lambda r: r["noise_rate"])
    return [r["noise_rate"] for r in filtered], [r[metric] for r in filtered]


def _scenarios(rows) -> list[str]:
    if HAS_PANDAS and isinstance(rows, __import__("pandas").DataFrame):
        return sorted(rows["scenario"].unique().tolist())
    return sorted({r["scenario"] for r in rows})


def _noise_levels(rows) -> list[float]:
    if HAS_PANDAS and isinstance(rows, __import__("pandas").DataFrame):
        return sorted(rows["noise_rate"].unique().tolist())
    return sorted({r["noise_rate"] for r in rows})


# ── Figure 1: Resilience Curves ───────────────────────────────────────────────

def plot_resilience(rows, out_dir: Path) -> None:
    scenarios = _scenarios(rows)
    n_scen = len(scenarios)

    # Layout: mean panel + one per scenario, max 3 per row
    n_cols = min(3, n_scen + 1)
    n_rows = int(np.ceil((n_scen + 1) / n_cols))
    fig, axes = plt.subplots(n_rows, n_cols,
                             figsize=(5.5 * n_cols, 4.2 * n_rows),
                             squeeze=False)
    fig.suptitle("Resilience Curves: TCR vs Noise Rate (ε)",
                 fontsize=14, fontweight="bold", y=1.01)

    all_axes = [ax for row in axes for ax in row]

    # Panel 0: mean TCR across all scenarios
    ax = all_axes[0]
    for proto, color in [("ACP", ACP_COLOR), ("MCP", MCP_COLOR)]:
        xs, ys = _pivot(rows, "tcr", proto)
        ax.plot(xs, ys,
                color=color, marker=MARKERS[proto], linestyle=LINES[proto],
                linewidth=2, markersize=6, label=proto)
    ax.set_title("Mean (all scenarios)", fontweight="bold")
    ax.set_xlabel("Noise rate ε")
    ax.set_ylabel("TCR")
    ax.set_ylim(-0.05, 1.05)
    ax.legend()
    ax.grid(True, alpha=0.3)
    ax.xaxis.set_major_formatter(mticker.FormatStrFormatter("%.2f"))

    # Per-scenario panels
    for idx, scen in enumerate(scenarios):
        ax = all_axes[idx + 1]
        for proto, color in [("ACP", ACP_COLOR), ("MCP", MCP_COLOR)]:
            xs, ys = _pivot_scenario(rows, "tcr", proto, scen)
            ax.plot(xs, ys,
                    color=color, marker=MARKERS[proto], linestyle=LINES[proto],
                    linewidth=2, markersize=6, label=proto)
        short = scen.replace("humaneval_", "he_").replace("spider_", "sp_").replace("toolbench_", "tb_")
        ax.set_title(short)
        ax.set_xlabel("Noise rate ε")
        ax.set_ylabel("TCR")
        ax.set_ylim(-0.05, 1.05)
        ax.legend(fontsize=8)
        ax.grid(True, alpha=0.3)
        ax.xaxis.set_major_formatter(mticker.FormatStrFormatter("%.2f"))

    # Hide unused axes
    for ax in all_axes[n_scen + 1:]:
        ax.set_visible(False)

    fig.tight_layout()
    path = out_dir / "resilience_curves.png"
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"  Saved: {path.relative_to(ROOT)}")


# ── Figure 2: Confusion Breakdown ─────────────────────────────────────────────

def plot_confusion(rows, out_dir: Path) -> None:
    noise_levels = _noise_levels(rows)
    x = np.arange(len(noise_levels))
    width = 0.35

    fig, axes = plt.subplots(1, 2, figsize=(13, 5), sharey=True)
    fig.suptitle("Confusion Matrix Breakdown vs Noise Rate",
                 fontsize=13, fontweight="bold")

    for ax, proto in zip(axes, ["ACP", "MCP"]):
        tps, fps, fns, tns = [], [], [], []
        for n in noise_levels:
            if HAS_PANDAS and isinstance(rows, __import__("pandas").DataFrame):
                sub = rows[(rows["protocol"] == proto) & (rows["noise_rate"] == n)]
                tps.append(sub["tp"].sum())
                fps.append(sub["fp"].sum())
                fns.append(sub["fn"].sum())
                tns.append(sub["tn"].sum())
            else:
                sub = [r for r in rows if r["protocol"] == proto and r["noise_rate"] == n]
                tps.append(sum(r["tp"] for r in sub))
                fps.append(sum(r["fp"] for r in sub))
                fns.append(sum(r["fn"] for r in sub))
                tns.append(sum(r["tn"] for r in sub))

        b_tn = ax.bar(x, tns, width, label="TN (correct abort)", color=TN_COLOR, alpha=0.85)
        b_fn = ax.bar(x, fns, width, bottom=tns, label="FN (strictness tax)", color=FN_COLOR, alpha=0.85)
        b_tp = ax.bar(x, tps, width,
                      bottom=[a + b for a, b in zip(tns, fns)],
                      label="TP (correct commit)", color=TP_COLOR, alpha=0.85)
        b_fp = ax.bar(x, fps, width,
                      bottom=[a + b + c for a, b, c in zip(tns, fns, tps)],
                      label="FP (wrong commit)", color=FP_COLOR, alpha=0.85)

        ax.set_title(f"{proto}", fontsize=12, fontweight="bold")
        ax.set_xticks(x)
        ax.set_xticklabels([f"ε={n:.2f}" for n in noise_levels])
        ax.set_xlabel("Noise rate ε")
        ax.set_ylabel("Trial count")
        ax.legend(fontsize=8, loc="upper left")
        ax.grid(True, axis="y", alpha=0.3)

    fig.tight_layout()
    path = out_dir / "confusion_breakdown.png"
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"  Saved: {path.relative_to(ROOT)}")


# ── Figure 3: FP Rate (Safety Metric) ────────────────────────────────────────

def plot_fp_rate(rows, out_dir: Path) -> None:
    fig, ax = plt.subplots(figsize=(7, 4.5))

    for proto, color in [("ACP", ACP_COLOR), ("MCP", MCP_COLOR)]:
        xs, ys = _pivot(rows, "fp_rate", proto)
        ax.plot(xs, ys,
                color=color, marker=MARKERS[proto], linestyle=LINES[proto],
                linewidth=2.5, markersize=7, label=proto)
        # Shade area under MCP curve to emphasise the risk
        if proto == "MCP":
            ax.fill_between(xs, 0, ys, color=color, alpha=0.08)

    ax.set_title("False Positive Rate vs Noise Rate\n"
                 "(fraction of sessions that committed a wrong answer)",
                 fontsize=11)
    ax.set_xlabel("Noise rate ε")
    ax.set_ylabel("FP rate  (FP / trials)")
    ax.set_ylim(-0.02, 1.05)
    ax.legend(fontsize=10)
    ax.grid(True, alpha=0.3)
    ax.xaxis.set_major_formatter(mticker.FormatStrFormatter("%.2f"))
    ax.yaxis.set_major_formatter(mticker.PercentFormatter(xmax=1.0))

    fig.tight_layout()
    path = out_dir / "fp_rate.png"
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"  Saved: {path.relative_to(ROOT)}")


# ── Figure 4: Token Efficiency ────────────────────────────────────────────────

def plot_token_efficiency(rows, out_dir: Path) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))

    # Left: avg tokens per trial
    ax = axes[0]
    for proto, color in [("ACP", ACP_COLOR), ("MCP", MCP_COLOR)]:
        xs, ys = _pivot(rows, "avg_tokens", proto)
        ax.plot(xs, ys,
                color=color, marker=MARKERS[proto], linestyle=LINES[proto],
                linewidth=2, markersize=6, label=proto)
    ax.set_title("Avg Tokens per Trial vs Noise Rate")
    ax.set_xlabel("Noise rate ε")
    ax.set_ylabel("Tokens")
    ax.legend()
    ax.grid(True, alpha=0.3)
    ax.xaxis.set_major_formatter(mticker.FormatStrFormatter("%.2f"))

    # Right: ACP execute vs overhead token split
    ax = axes[1]
    xs_e, ys_e = _pivot(rows, "avg_execute_tokens",  "ACP")
    xs_o, ys_o = _pivot(rows, "avg_overhead_tokens", "ACP")
    if xs_e and xs_o:
        ax.plot(xs_e, ys_e, color=ACP_COLOR, marker="o", linestyle="-",
                linewidth=2, markersize=6, label="ACP execute tokens")
        ax.plot(xs_o, ys_o, color=ACP_COLOR, marker="^", linestyle=":",
                linewidth=2, markersize=6, label="ACP overhead tokens")
    xs_m, ys_m = _pivot(rows, "avg_tokens", "MCP")
    ax.plot(xs_m, ys_m, color=MCP_COLOR, marker="s", linestyle="--",
            linewidth=2, markersize=6, label="MCP total tokens")
    ax.set_title("ACP Token Breakdown vs Noise Rate\n(execute = task work, overhead = protocol)")
    ax.set_xlabel("Noise rate ε")
    ax.set_ylabel("Tokens")
    ax.legend(fontsize=8)
    ax.grid(True, alpha=0.3)
    ax.xaxis.set_major_formatter(mticker.FormatStrFormatter("%.2f"))

    fig.tight_layout()
    path = out_dir / "token_efficiency.png"
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"  Saved: {path.relative_to(ROOT)}")


# ── Figure 5: Precision / Recall ──────────────────────────────────────────────

def plot_precision_recall(rows, out_dir: Path) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))

    for ax, metric, title in [
        (axes[0], "precision", "Precision vs Noise Rate\n(TP / (TP + FP))"),
        (axes[1], "recall",    "Recall vs Noise Rate\n(TP / (TP + FN))"),
    ]:
        for proto, color in [("ACP", ACP_COLOR), ("MCP", MCP_COLOR)]:
            xs, ys = _pivot(rows, metric, proto)
            # Drop NaN entries (undefined when denominator is 0)
            pairs = [(x, y) for x, y in zip(xs, ys) if not np.isnan(y)]
            if pairs:
                px, py = zip(*pairs)
                ax.plot(px, py,
                        color=color, marker=MARKERS[proto], linestyle=LINES[proto],
                        linewidth=2, markersize=6, label=proto)
        ax.set_title(title, fontsize=10)
        ax.set_xlabel("Noise rate ε")
        ax.set_ylabel(metric.capitalize())
        ax.set_ylim(-0.05, 1.05)
        ax.legend()
        ax.grid(True, alpha=0.3)
        ax.xaxis.set_major_formatter(mticker.FormatStrFormatter("%.2f"))

    fig.tight_layout()
    path = out_dir / "precision_recall.png"
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"  Saved: {path.relative_to(ROOT)}")


# ── Aggregated CSV ────────────────────────────────────────────────────────────

def save_aggregated_csv(rows: list[dict], out_dir: Path) -> None:
    if not rows:
        return
    path = out_dir / "aggregated.csv"
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print(f"  Saved: {path.relative_to(ROOT)}")


# ── Text Report ───────────────────────────────────────────────────────────────

def save_report(rows: list[dict], out_dir: Path, run_dirs: list[Path]) -> None:
    noise_levels = _noise_levels(rows)
    scenarios    = _scenarios(rows)
    lines = []

    lines.append("# ACP vs MCP — Aggregated Analysis Report")
    lines.append("")
    lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"Runs aggregated: {len(run_dirs)}")
    lines.append(f"Noise levels: {[f'{n:.2f}' for n in noise_levels]}")
    lines.append(f"Scenarios: {', '.join(f'`{s}`' for s in scenarios)}")
    lines.append("")

    # Mean TCR table
    lines.append("## Mean TCR Across All Scenarios")
    lines.append("")
    lines.append("| ε | ACP TCR | MCP TCR | Δ | Winner |")
    lines.append("|---|---|---|---|---|")
    for n in noise_levels:
        def _mean_tcr(proto):
            sub = [r for r in rows if r["protocol"] == proto and r["noise_rate"] == n]
            return np.mean([r["tcr"] for r in sub]) if sub else float("nan")
        a, m = _mean_tcr("ACP"), _mean_tcr("MCP")
        delta = a - m
        winner = "**ACP**" if a > m + 0.01 else ("**MCP**" if m > a + 0.01 else "Tied")
        lines.append(f"| {n:.2f} | {a:.3f} | {m:.3f} | {delta:+.3f} | {winner} |")
    lines.append("")

    # FP Rate table
    lines.append("## False Positive Rate (Wrong Answers Committed)")
    lines.append("")
    lines.append("| ε | ACP FP Rate | MCP FP Rate | MCP FP Rate / ACP FP Rate |")
    lines.append("|---|---|---|---|")
    for n in noise_levels:
        def _mean_fp(proto):
            sub = [r for r in rows if r["protocol"] == proto and r["noise_rate"] == n]
            return np.mean([r["fp_rate"] for r in sub]) if sub else float("nan")
        a_fp, m_fp = _mean_fp("ACP"), _mean_fp("MCP")
        ratio = f"{m_fp / a_fp:.1f}×" if a_fp > 0.001 else ("∞" if m_fp > 0 else "—")
        lines.append(f"| {n:.2f} | {a_fp:.3f} | {m_fp:.3f} | {ratio} |")
    lines.append("")

    # Key findings
    lines.append("## Key Findings")
    lines.append("")

    # TCR drop at max noise
    max_noise = max(noise_levels) if noise_levels else None
    if max_noise is not None:
        sub_acp = [r for r in rows if r["protocol"] == "ACP" and r["noise_rate"] == max_noise]
        sub_mcp = [r for r in rows if r["protocol"] == "MCP" and r["noise_rate"] == max_noise]
        if sub_acp and sub_mcp:
            acp_tcr = np.mean([r["tcr"] for r in sub_acp])
            mcp_tcr = np.mean([r["tcr"] for r in sub_mcp])
            acp_fp  = np.mean([r["fp_rate"] for r in sub_acp])
            mcp_fp  = np.mean([r["fp_rate"] for r in sub_mcp])
            lines.append(f"- At ε={max_noise:.2f}: ACP TCR={acp_tcr:.2f}, MCP TCR={mcp_tcr:.2f} "
                         f"(Δ={acp_tcr - mcp_tcr:+.2f})")
            lines.append(f"- At ε={max_noise:.2f}: ACP FP rate={acp_fp:.2f}, MCP FP rate={mcp_fp:.2f}")
    lines.append("")

    lines.append("## Figures")
    lines.append("")
    for fname, desc in [
        ("resilience_curves.png",   "TCR vs ε for ACP and MCP — overall mean + per scenario"),
        ("confusion_breakdown.png", "TP/FP/FN/TN stacked bars vs ε per protocol"),
        ("fp_rate.png",             "FP rate vs ε — fraction of sessions that committed a wrong answer"),
        ("token_efficiency.png",    "Avg tokens per trial vs ε — ACP task/overhead split"),
        ("precision_recall.png",    "Precision and recall vs ε"),
    ]:
        lines.append(f"- **{fname}**: {desc}")
    lines.append("")

    path = out_dir / "report.md"
    with open(path, "w") as f:
        f.write("\n".join(lines))
    print(f"  Saved: {path.relative_to(ROOT)}")


# ── CLI ───────────────────────────────────────────────────────────────────────

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Aggregate benchmark runs and generate analysis figures."
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument(
        "--label-prefix", "-p",
        help="Aggregate all run directories whose name contains this string. "
             "E.g. --label-prefix sweep-eps",
    )
    group.add_argument(
        "--runs", "-r",
        nargs="+",
        help="Explicit list of run directory paths to aggregate.",
    )
    parser.add_argument(
        "--output", "-o",
        default=None,
        help="Output directory (default: logs/analysis/<timestamp>_<label-prefix>)",
    )
    parser.add_argument(
        "--no-plots",
        action="store_true",
        help="Skip figure generation (just save aggregated.csv and report.md).",
    )

    args = parser.parse_args()

    # Resolve run dirs
    if args.runs:
        run_dirs = [Path(r) for r in args.runs]
        missing = [r for r in run_dirs if not r.exists()]
        if missing:
            print(f"[ERROR] Run directories not found: {missing}", file=sys.stderr)
            return 1
    else:
        run_dirs = discover_runs(args.label_prefix)
        if not run_dirs:
            print(f"[ERROR] No run directories found with label prefix '{args.label_prefix}' "
                  f"under {RUNS_DIR}", file=sys.stderr)
            return 1

    print(f"\n[analyze] Found {len(run_dirs)} run(s):")
    for d in run_dirs:
        print(f"  {d.name}")

    # Output directory
    if args.output:
        out_dir = Path(args.output)
    else:
        ts    = datetime.now().strftime("%Y-%m-%d_%H%M%S")
        slug  = args.label_prefix or "custom"
        out_dir = ANAL_DIR / f"{ts}_{slug}"
    out_dir = out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    try:
        display_path = out_dir.relative_to(ROOT)
    except ValueError:
        display_path = out_dir
    print(f"\n[analyze] Output: {display_path}")

    # Load and aggregate
    raw_rows = load_runs(run_dirs)
    if not raw_rows:
        print("[ERROR] No data rows loaded.", file=sys.stderr)
        return 1

    print(f"[analyze] Loaded {len(raw_rows)} aggregate rows "
          f"({len({r['noise_rate'] for r in raw_rows})} noise levels, "
          f"{len({r['scenario'] for r in raw_rows})} scenarios)")

    rows = rows_to_df(raw_rows)

    # Save aggregated CSV first (cheap, always done)
    save_aggregated_csv(raw_rows, out_dir)

    # Generate figures
    if not args.no_plots:
        print("\n[analyze] Generating figures...")
        plot_resilience(rows, out_dir)
        plot_confusion(rows, out_dir)
        plot_fp_rate(rows, out_dir)
        plot_token_efficiency(rows, out_dir)
        plot_precision_recall(rows, out_dir)

    # Text report
    save_report(raw_rows, out_dir, run_dirs)

    print(f"\n[analyze] Done. Artifacts in logs/analysis/{out_dir.name}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
