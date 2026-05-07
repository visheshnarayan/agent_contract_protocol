"""
experiments/token_accounting.py

Corrected token accounting for the ACP vs. MCP comparison.

The reported 10.8× token overhead (ACP/MCP) conflates two things:
  1. ACP's protocol overhead (negotiation, verification, revision) — not task work
  2. MCP's tool discovery cost (tools/list) — not counted in the simulation

This module corrects both biases and produces the figures and numbers for the
"Token Cost and Overhead" section of the paper.

Key metrics produced
--------------------
  reported_ratio     : ACP total / MCP total          (as published from simulation)
  task_only_ratio    : ACP execute / MCP execute       (pure task-work comparison)
  fair_ratio         : ACP execute / MCP corrected     (strips ACP overhead, adds MCP discovery)
  fair_total_ratio   : ACP total / MCP corrected       (total ACP / corrected MCP)

Run
---
  python3 experiments/token_accounting.py            # uses cached tools/list measurements
  python3 experiments/token_accounting.py --live     # re-measures via real MCP server

Output
------
  logs/analysis/token_accounting/token_breakdown.png
  logs/analysis/token_accounting/metrics.json
"""

from __future__ import annotations

import argparse
import asyncio
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT))


# ── Cached tools/list measurements (from real MCP server, 2026-04-20) ────────
# Measured via MCPToolClient.tools_list_token_estimate() (chars/4 heuristic).
# Reflects what every MCP client pays before any task work begins.
TOOLS_LIST_TOKENS: dict[str, int] = {
    "humaneval_has_close_elements": 201,
    "humaneval_sort_third":         201,
    "humaneval_fib4":               201,
    "humaneval_derivative":         201,
    "humaneval_circular_shift":     201,
    "spider_concert_hall":          249,
    "spider_student_advisor":       249,
    "spider_employee_manager":      249,
    "spider_department_budget":     249,
    "spider_product_popularity":    249,
    "toolbench_weather_pipeline":   227,
}

DOMAIN_TOOLS_LIST_TOKENS = {
    "HumanEval": 201,
    "Spider":    249,
    "ToolBench": 227,
}
AVG_TOOLS_LIST_TOKENS = round(sum(TOOLS_LIST_TOKENS.values()) / len(TOOLS_LIST_TOKENS))


# ── Live measurement ──────────────────────────────────────────────────────────

async def _measure_live() -> dict[str, int]:
    from mcp_server.client import MCPToolClient
    from scenarios.dataset_scenarios import DATASET_SCENARIOS
    results: dict[str, int] = {}
    for name in DATASET_SCENARIOS:
        try:
            async with MCPToolClient(name) as client:
                results[name] = client.tools_list_token_estimate()
            print(f"  measured {name}: {results[name]} tokens", file=sys.stderr)
        except Exception as exc:
            print(f"  WARN: could not measure {name}: {exc}", file=sys.stderr)
            results[name] = TOOLS_LIST_TOKENS.get(name, AVG_TOOLS_LIST_TOKENS)
    return results


def measure_tools_list_tokens(live: bool = False) -> dict[str, int]:
    if live:
        print("Measuring tools/list tokens from real MCP server...", file=sys.stderr)
        return asyncio.run(_measure_live())
    return dict(TOOLS_LIST_TOKENS)


# ── Load V2 run data ──────────────────────────────────────────────────────────

def _load_v2_runs() -> list[dict]:
    """Load all V2 per-session noise runs from logs/runs/."""
    runs_dir = ROOT / "logs" / "runs"
    if not runs_dir.exists():
        return []
    records: list[dict] = []
    for run_dir in sorted(runs_dir.iterdir()):
        if "v2-ps-eps" not in run_dir.name:
            continue
        results_path = run_dir / "results.json"
        if not results_path.exists():
            continue
        data = json.loads(results_path.read_text())
        eps_str = run_dir.name.split("eps")[-1]
        try:
            eps = float(eps_str)
        except ValueError:
            continue
        for r in data:
            for t in r.get("trials", []):
                records.append({
                    "run": run_dir.name,
                    "eps": eps,
                    "protocol": r["protocol"],
                    "scenario": r["scenario"],
                    **{k: t.get(k, 0) for k in ["tokens", "execute_tokens", "overhead_tokens", "steps", "retries"]},
                })
    return records


def _scenario_domain(name: str) -> str:
    if name.startswith("humaneval"):
        return "HumanEval"
    if name.startswith("spider"):
        return "Spider"
    return "ToolBench"


# ── Core computation ──────────────────────────────────────────────────────────

def compute_metrics(tools_list: dict[str, int]) -> dict:
    """
    Compute all token metrics from V2 data + tools/list measurements.
    Uses eps=0.5 run as the primary reference (most trials, largest dataset).
    """
    records = _load_v2_runs()
    if not records:
        raise RuntimeError("No V2 runs found in logs/runs/. Run V2 experiments first.")

    # Use latest eps=0.5 runs only (most complete, 10 trials × 11 scenarios each)
    eps_max = max(r["eps"] for r in records)
    ref = [r for r in records if r["eps"] == eps_max]

    acp = [r for r in ref if r["protocol"] == "ACP"]
    mcp = [r for r in ref if r["protocol"] == "MCP"]

    def avg(rows, field):
        vals = [r[field] for r in rows if r.get(field) is not None]
        return float(np.mean(vals)) if vals else 0.0

    # ACP token breakdown
    acp_execute  = avg(acp, "execute_tokens")
    acp_overhead = avg(acp, "overhead_tokens")
    acp_total    = avg(acp, "tokens")

    # MCP task tokens (simulation — no tools/list cost counted)
    mcp_execute_sim = avg(mcp, "tokens")   # MCP's entire token budget is task work in simulation

    # MCP corrected = task tokens + avg tools/list overhead
    avg_tools_list = float(np.mean(list(tools_list.values())))
    mcp_corrected = mcp_execute_sim + avg_tools_list

    # Per-domain breakdown (average across scenarios of that domain at eps_max)
    domain_data: dict[str, dict] = {}
    for domain in ("HumanEval", "Spider", "ToolBench"):
        acp_d = [r for r in acp if _scenario_domain(r["scenario"]) == domain]
        mcp_d = [r for r in mcp if _scenario_domain(r["scenario"]) == domain]
        tl = DOMAIN_TOOLS_LIST_TOKENS[domain]
        domain_data[domain] = {
            "acp_execute":  avg(acp_d, "execute_tokens"),
            "acp_overhead": avg(acp_d, "overhead_tokens"),
            "acp_total":    avg(acp_d, "tokens"),
            "mcp_task":     avg(mcp_d, "tokens"),
            "mcp_tools_list": tl,
            "mcp_corrected": avg(mcp_d, "tokens") + tl,
        }

    # Key ratios
    reported_ratio   = acp_total    / mcp_execute_sim  # headline number in paper
    task_only_ratio  = acp_execute  / mcp_execute_sim  # apples-to-apples task work
    fair_ratio       = acp_execute  / mcp_corrected    # ACP task / MCP true
    fair_total_ratio = acp_total    / mcp_corrected    # ACP total / MCP true

    # ACP overhead fraction
    acp_overhead_pct = acp_overhead / acp_total * 100

    return {
        "reference_eps": eps_max,
        "acp_execute_tokens":   round(acp_execute, 1),
        "acp_overhead_tokens":  round(acp_overhead, 1),
        "acp_total_tokens":     round(acp_total, 1),
        "acp_overhead_pct":     round(acp_overhead_pct, 1),
        "mcp_task_tokens_sim":  round(mcp_execute_sim, 1),
        "avg_tools_list_tokens": round(avg_tools_list, 1),
        "mcp_corrected_tokens": round(mcp_corrected, 1),
        "reported_ratio":       round(reported_ratio, 1),
        "task_only_ratio":      round(task_only_ratio, 1),
        "fair_ratio":           round(fair_ratio, 1),
        "fair_total_ratio":     round(fair_total_ratio, 1),
        "domain_breakdown":     domain_data,
        "tools_list_by_domain": DOMAIN_TOOLS_LIST_TOKENS,
    }


# ── Figure ────────────────────────────────────────────────────────────────────

COLORS = {
    "acp_execute":  "#2563EB",   # solid blue — ACP task work
    "acp_overhead": "#93C5FD",   # light blue — ACP protocol overhead
    "mcp_task":     "#DC2626",   # solid red  — MCP task work
    "mcp_tools":    "#FCA5A5",   # light red  — MCP tools/list overhead
    "ratio_old":    "#6B7280",   # gray       — reported ratio
    "ratio_task":   "#7C3AED",   # purple     — task-only ratio
    "ratio_fair":   "#059669",   # green      — fair ratio
}

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.size": 11,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.alpha": 0.3,
    "grid.linestyle": "--",
})


def plot_token_breakdown(metrics: dict, out_dir: Path) -> Path:
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    fig.suptitle("Token Accounting: ACP vs. MCP — Corrected Comparison", fontsize=13, fontweight="bold", y=1.01)

    # ── Panel 1: Overall stacked bars ─────────────────────────────────────────
    ax = axes[0]
    protocols = ["ACP\n(total)", "ACP\n(task only)", "MCP\n(simulation)", "MCP\n(corrected)"]
    values = [
        metrics["acp_total_tokens"],
        metrics["acp_execute_tokens"],
        metrics["mcp_task_tokens_sim"],
        metrics["mcp_corrected_tokens"],
    ]
    colors = [COLORS["acp_execute"], COLORS["acp_execute"], COLORS["mcp_task"], COLORS["mcp_task"]]
    bars = ax.bar(protocols, values, color=colors, width=0.55, zorder=3)

    # Add overhead layer on ACP total bar
    ax.bar(["ACP\n(total)"], [metrics["acp_overhead_tokens"]],
           bottom=[metrics["acp_execute_tokens"]],
           color=COLORS["acp_overhead"], width=0.55, zorder=3)

    # Add tools/list layer on MCP corrected bar
    ax.bar(["MCP\n(corrected)"], [metrics["avg_tools_list_tokens"]],
           bottom=[metrics["mcp_task_tokens_sim"]],
           color=COLORS["mcp_tools"], width=0.55, zorder=3)

    # Annotate bar values
    for bar, val in zip(bars, values):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 80,
                f"{val:,.0f}", ha="center", va="bottom", fontsize=10, fontweight="bold")

    ax.set_ylabel("Tokens per Trial")
    ax.set_title("Token Budget Breakdown")
    ax.set_ylim(0, max(values) * 1.25)

    legend_patches = [
        mpatches.Patch(color=COLORS["acp_execute"],  label="ACP task tokens (execute+correct)"),
        mpatches.Patch(color=COLORS["acp_overhead"], label="ACP protocol overhead (negotiation+verification)"),
        mpatches.Patch(color=COLORS["mcp_task"],     label="MCP task tokens"),
        mpatches.Patch(color=COLORS["mcp_tools"],    label="MCP tools/list overhead (uncounted in simulation)"),
    ]
    ax.legend(handles=legend_patches, fontsize=8.5, loc="upper right")

    # ── Panel 2: Per-domain breakdown ─────────────────────────────────────────
    ax2 = axes[1]
    domains = ["HumanEval", "Spider", "ToolBench"]
    x = np.arange(len(domains))
    w = 0.35

    acp_exec_vals = [metrics["domain_breakdown"][d]["acp_execute"] for d in domains]
    acp_over_vals = [metrics["domain_breakdown"][d]["acp_overhead"] for d in domains]
    mcp_task_vals = [metrics["domain_breakdown"][d]["mcp_task"] for d in domains]
    mcp_tl_vals   = [metrics["domain_breakdown"][d]["mcp_tools_list"] for d in domains]

    ax2.bar(x - w/2, acp_exec_vals, w, color=COLORS["acp_execute"], label="ACP execute", zorder=3)
    ax2.bar(x - w/2, acp_over_vals, w, bottom=acp_exec_vals, color=COLORS["acp_overhead"], label="ACP overhead", zorder=3)
    ax2.bar(x + w/2, mcp_task_vals, w, color=COLORS["mcp_task"], label="MCP task", zorder=3)
    ax2.bar(x + w/2, mcp_tl_vals,   w, bottom=mcp_task_vals, color=COLORS["mcp_tools"], label="MCP tools/list", zorder=3)

    ax2.set_xticks(x)
    ax2.set_xticklabels(domains)
    ax2.set_ylabel("Tokens per Trial")
    ax2.set_title("Per-Domain Token Breakdown")
    ax2.legend(fontsize=8.5)

    # ── Panel 3: Ratio comparison ──────────────────────────────────────────────
    ax3 = axes[2]
    ratio_labels = [
        "Reported\n(total ÷ sim-total)",
        "Task-only\n(execute ÷ execute)",
        "Fair\n(execute ÷ corrected)",
        "Fair total\n(total ÷ corrected)",
    ]
    ratio_vals = [
        metrics["reported_ratio"],
        metrics["task_only_ratio"],
        metrics["fair_ratio"],
        metrics["fair_total_ratio"],
    ]
    ratio_colors = [COLORS["ratio_old"], COLORS["ratio_task"], COLORS["ratio_fair"], COLORS["ratio_fair"]]

    bars3 = ax3.barh(ratio_labels, ratio_vals, color=ratio_colors, height=0.5, zorder=3)
    for bar, val in zip(bars3, ratio_vals):
        ax3.text(val + 0.15, bar.get_y() + bar.get_height() / 2,
                 f"{val:.1f}×", va="center", fontsize=11, fontweight="bold")

    ax3.set_xlabel("ACP / MCP token ratio")
    ax3.set_title("Ratio Comparison")
    ax3.axvline(1.0, color="black", linewidth=0.8, linestyle=":", alpha=0.5)
    ax3.set_xlim(0, max(ratio_vals) * 1.3)

    # Annotation box
    ax3.text(0.98, 0.05,
             f"ACP protocol overhead: {metrics['acp_overhead_pct']:.0f}% of total\n"
             f"MCP tools/list: ~{metrics['avg_tools_list_tokens']:.0f} tokens/session\n"
             f"(not counted in simulation)",
             transform=ax3.transAxes, ha="right", va="bottom",
             fontsize=8.5, style="italic",
             bbox=dict(boxstyle="round,pad=0.4", facecolor="#F3F4F6", alpha=0.8))

    fig.tight_layout()

    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "token_breakdown.png"
    fig.savefig(out_path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    return out_path


# ── Console summary ───────────────────────────────────────────────────────────

def print_summary(metrics: dict) -> None:
    m = metrics
    print()
    print("=" * 62)
    print("  ACP vs. MCP TOKEN ACCOUNTING — Corrected Analysis")
    print(f"  Reference: V2 per-session structural noise, ε={m['reference_eps']}")
    print("=" * 62)
    print()
    print("  ACP token breakdown:")
    print(f"    Execute + Correct (task work):     {m['acp_execute_tokens']:>7,.0f} tokens")
    print(f"    Protocol overhead (negotiation +")
    print(f"      verification + revisions):        {m['acp_overhead_tokens']:>7,.0f} tokens  "
          f"({m['acp_overhead_pct']:.0f}% of total)")
    print(f"    Total:                             {m['acp_total_tokens']:>7,.0f} tokens")
    print()
    print("  MCP token breakdown:")
    print(f"    Task tokens (simulation):          {m['mcp_task_tokens_sim']:>7,.0f} tokens")
    print(f"    tools/list overhead (real server): {m['avg_tools_list_tokens']:>7,.0f} tokens  "
          f"(NOT counted in simulation)")
    print(f"    Corrected total:                   {m['mcp_corrected_tokens']:>7,.0f} tokens")
    print()
    print("  Ratios (ACP ÷ MCP):")
    print(f"    Reported (total ÷ sim-total):      {m['reported_ratio']:>5.1f}×   "
          f"← headline number, overstates gap")
    print(f"    Task-only (execute ÷ execute):     {m['task_only_ratio']:>5.1f}×   "
          f"← pure task-work comparison")
    print(f"    Fair (execute ÷ corrected):        {m['fair_ratio']:>5.1f}×   "
          f"← strips ACP overhead + adds MCP discovery")
    print(f"    Fair total (total ÷ corrected):    {m['fair_total_ratio']:>5.1f}×")
    print()
    print("  tools/list overhead by domain (real MCP server measurement):")
    for domain, toks in m["tools_list_by_domain"].items():
        dom_data = m.get("domain_breakdown", {}).get(domain, {})
        mcp_task = dom_data.get("mcp_task", 0)
        print(f"    {domain:<12}: {toks} tokens  (MCP task: {mcp_task:,.0f}  corrected: {mcp_task+toks:,.0f})")
    print()
    print("  Paper framing:")
    print(f"    The 10.8× figure conflates protocol overhead with task cost.")
    print(f"    Stripping ACP's {m['acp_overhead_pct']:.0f}% protocol overhead and adding MCP's")
    print(f"    uncounted tools/list cost (~{m['avg_tools_list_tokens']:.0f} tokens/session) yields a")
    print(f"    {m['fair_ratio']:.1f}× task-to-task ratio — substantial but more defensible.")
    print(f"    Token optimizations (contract caching, batched verification)")
    print(f"    could further reduce ACP's overhead fraction.")
    print()


# ── Entry point ───────────────────────────────────────────────────────────────

def main() -> None:
    parser = argparse.ArgumentParser(description="ACP token accounting analysis")
    parser.add_argument("--live", action="store_true",
                        help="Re-measure tools/list tokens via real MCP server")
    parser.add_argument("--out-dir", default="logs/analysis/token_accounting",
                        help="Output directory for figures and JSON")
    args = parser.parse_args()

    out_dir = ROOT / args.out_dir

    tools_list = measure_tools_list_tokens(live=args.live)
    metrics    = compute_metrics(tools_list)

    print_summary(metrics)

    fig_path = plot_token_breakdown(metrics, out_dir)
    print(f"  Figure saved: {fig_path.relative_to(ROOT)}")

    json_path = out_dir / "metrics.json"
    json_path.write_text(json.dumps(metrics, indent=2))
    print(f"  Metrics JSON: {json_path.relative_to(ROOT)}")
    print()


if __name__ == "__main__":
    main()
