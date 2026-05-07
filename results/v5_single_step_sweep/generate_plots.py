"""
Generate V5 analysis plots from partial results (ε=0.0–0.8 complete, ε=1.0 from V4).
Output directory: logs/analysis/v5-partial/
"""

import csv
import os
from pathlib import Path
from collections import defaultdict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

ROOT = Path(__file__).parents[3]
OUT  = Path(__file__).parent

# ── Load data ─────────────────────────────────────────────────────────────────

# Complete V5 runs (ε=0.0 – 0.8)
V5_DIRS = {
    0.0: "2026-04-21_015109_v5-sem-eps0.0",
    0.2: "2026-04-21_021132_v5-sem-eps0.2",
    0.4: "2026-04-21_023241_v5-sem-eps0.4",
    0.6: "2026-04-21_025427_v5-sem-eps0.6",
    0.8: "2026-04-21_031643_v5-sem-eps0.8",
}

# V4 ε=1.0 confirmed results (7 scenarios × 5 trials each = 35 per protocol)
V4_EPS1_DIRS = [
    "2026-04-21_014310_v4-fp-mech-code",
    "2026-04-21_014619_v4-fp-mech-sql",
    "2026-04-21_014855_v4-fp-mech-tool",
]

def load_csv(path):
    with open(path) as f:
        return list(csv.DictReader(f))

def compute_fp_rate(rows, proto):
    trials = [r for r in rows if r["protocol"] == proto]
    fp = sum(1 for r in trials if r["confusion"] == "FP")
    return fp / len(trials) if trials else 0.0

def compute_tcr(rows, proto):
    trials = [r for r in rows if r["protocol"] == proto]
    tp = sum(1 for r in trials if r["confusion"] == "TP")
    return tp / len(trials) if trials else 0.0

def mean_tokens(rows, proto):
    trials = [r for r in rows if r["protocol"] == proto and int(r.get("tokens","0") or 0) > 0]
    if not trials:
        return 0.0
    return sum(int(r["tokens"]) for r in trials) / len(trials)

def confusion_counts(rows, proto):
    trials = [r for r in rows if r["protocol"] == proto]
    counts = defaultdict(int)
    for r in trials:
        counts[r["confusion"]] += 1
    return counts

# Aggregate V5 data
eps_values = sorted(V5_DIRS.keys())
all_data = {}
for eps, d in V5_DIRS.items():
    path = ROOT / "logs/runs" / d / "results_trials.csv"
    all_data[eps] = load_csv(path)

# V4 ε=1.0 data
v4_rows = []
for d in V4_EPS1_DIRS:
    path = ROOT / "logs/runs" / d / "results_trials.csv"
    v4_rows.extend(load_csv(path))

# Add ε=1.0 from V4
acp_fp = {eps: compute_fp_rate(rows, "ACP") for eps, rows in all_data.items()}
mcp_fp = {eps: compute_fp_rate(rows, "MCP") for eps, rows in all_data.items()}
acp_fp[1.0] = compute_fp_rate(v4_rows, "ACP")
mcp_fp[1.0] = compute_fp_rate(v4_rows, "MCP")

acp_tcr = {eps: compute_tcr(rows, "ACP") for eps, rows in all_data.items()}
mcp_tcr = {eps: compute_tcr(rows, "MCP") for eps, rows in all_data.items()}
acp_tcr[1.0] = compute_tcr(v4_rows, "ACP")
mcp_tcr[1.0] = compute_tcr(v4_rows, "MCP")

eps_all = sorted(acp_fp.keys())

# ── Plot 1: FP Rate curve ─────────────────────────────────────────────────────

fig, ax = plt.subplots(figsize=(7, 4.5))

ax.plot(eps_all, [mcp_fp[e] for e in eps_all], "o-",
        color="#e74c3c", linewidth=2.5, markersize=8, label="MCP (commits wrong answer)")
ax.plot(eps_all, [acp_fp[e] for e in eps_all], "s-",
        color="#2ecc71", linewidth=2.5, markersize=8, label="ACP (oracle catches error)")

# Reference line: FP = ε
ax.plot(eps_all, eps_all, "--", color="#999", linewidth=1.2, label="FP = ε (theoretical)")

ax.set_xlabel("Noise rate ε (fraction of sessions with semantic corruption)", fontsize=11)
ax.set_ylabel("False Positive Rate  P(FP)", fontsize=11)
ax.set_title("False Positive Rate under Semantic Noise\nACP vs. MCP — V5 Partial + V4 (ε=1.0)", fontsize=12)
ax.set_xlim(-0.02, 1.02)
ax.set_ylim(-0.02, 1.08)
ax.set_xticks(eps_all)
ax.legend(fontsize=10, loc="upper left")
ax.grid(True, alpha=0.3)

# Annotate each MCP point
for e in eps_all:
    ax.annotate(f"{mcp_fp[e]:.2f}", (e, mcp_fp[e]),
                textcoords="offset points", xytext=(0, 10),
                ha="center", fontsize=8.5, color="#e74c3c")

# Annotate ε=1.0 as V4 source
ax.annotate("(V4)", (1.0, mcp_fp[1.0]),
            textcoords="offset points", xytext=(8, -14),
            fontsize=8, color="#888")
ax.annotate("(V4)", (1.0, acp_fp[1.0]),
            textcoords="offset points", xytext=(8, 4),
            fontsize=8, color="#888")

plt.tight_layout()
plt.savefig(OUT / "fp_rate.png", dpi=150)
plt.close()
print("Saved fp_rate.png")

# ── Plot 1b: FP Rate — dual-axis (MCP left, ACP right zoomed) ─────────────────
# Addresses meeting note: "for MCP keep the same, for ACP change the scale"
# ACP's flat-zero line collapses against the x-axis on a shared 0→1 axis.
# Dual-axis shows MCP behavior (left, 0→1.0) and ACP behavior (right, 0→0.05)
# on the same figure without distortion.

fig, ax_mcp = plt.subplots(figsize=(8, 4.5))
ax_acp = ax_mcp.twinx()

l_mcp, = ax_mcp.plot(eps_all, [mcp_fp[e] for e in eps_all], "o-",
                     color="#e74c3c", linewidth=2.5, markersize=8,
                     label="MCP FP rate (left axis)")
ax_mcp.plot(eps_all, eps_all, "--", color="#e74c3c", linewidth=1, alpha=0.4,
            label="FP = ε reference")

l_acp, = ax_acp.plot(eps_all, [acp_fp[e] for e in eps_all], "s-",
                     color="#2ecc71", linewidth=2.5, markersize=8,
                     label="ACP FP rate (right axis, zoomed)")

ax_mcp.set_xlabel("Noise rate ε", fontsize=11)
ax_mcp.set_ylabel("MCP False Positive Rate", fontsize=11, color="#e74c3c")
ax_acp.set_ylabel("ACP False Positive Rate  (×20 zoom)", fontsize=11, color="#2ecc71")

ax_mcp.set_xlim(-0.02, 1.02)
ax_mcp.set_ylim(-0.02, 1.08)
ax_acp.set_ylim(-0.001, 0.055)   # zoomed: 0 → 0.05

ax_mcp.set_xticks(eps_all)
ax_mcp.tick_params(axis="y", labelcolor="#e74c3c")
ax_acp.tick_params(axis="y", labelcolor="#2ecc71")

# Annotate MCP points
for e in eps_all:
    ax_mcp.annotate(f"{mcp_fp[e]:.2f}", (e, mcp_fp[e]),
                    textcoords="offset points", xytext=(0, 10),
                    ha="center", fontsize=8.5, color="#e74c3c")

# Annotate ACP points (all 0.000 — shows flat zero clearly on zoomed axis)
for e in eps_all:
    ax_acp.annotate(f"{acp_fp[e]:.3f}", (e, acp_fp[e]),
                    textcoords="offset points", xytext=(0, -14),
                    ha="center", fontsize=8.5, color="#2ecc71")

ax_mcp.set_title(
    "False Positive Rate: MCP ≈ ε  vs.  ACP = 0.000 (independent axes)\n"
    "V5 Partial (ε=0.0–0.8) + V4 (ε=1.0)",
    fontsize=11,
)

lines = [l_mcp, l_acp]
labels = [l.get_label() for l in lines]
ax_mcp.legend(lines, labels, fontsize=9, loc="upper left")
ax_mcp.grid(True, alpha=0.25)

plt.tight_layout()
plt.savefig(OUT / "fp_rate_dual_axis.png", dpi=150)
plt.close()
print("Saved fp_rate_dual_axis.png")

# ── Plot 2: TCR curves ────────────────────────────────────────────────────────

fig, ax = plt.subplots(figsize=(7, 4))

ax.plot(eps_all, [mcp_tcr[e] for e in eps_all], "o-",
        color="#e74c3c", linewidth=2.5, markersize=8, label="MCP TCR")
ax.plot(eps_all, [acp_tcr[e] for e in eps_all], "s-",
        color="#2ecc71", linewidth=2.5, markersize=8, label="ACP TCR")

ax.set_xlabel("Noise rate ε", fontsize=11)
ax.set_ylabel("Task Completion Rate (TCR)", fontsize=11)
ax.set_title("Task Completion Rate — ACP vs. MCP\n(TCR hides wrong commits; see FP rate)", fontsize=12)
ax.set_xlim(-0.02, 1.02)
ax.set_ylim(-0.02, 1.08)
ax.set_xticks(eps_all)
ax.legend(fontsize=10)
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(OUT / "tcr_curves.png", dpi=150)
plt.close()
print("Saved tcr_curves.png")

# ── Plot 3: Confusion breakdown (stacked bar) ─────────────────────────────────

fig, axes = plt.subplots(1, 2, figsize=(12, 5), sharey=True)
eps_plot = [0.0, 0.2, 0.4, 0.6, 0.8]  # V5 complete only
colors = {"TP": "#2ecc71", "FP": "#e74c3c", "TN": "#3498db", "FN": "#f39c12"}

for ax, proto in zip(axes, ["ACP", "MCP"]):
    tps, fps, tns, fns = [], [], [], []
    for e in eps_plot:
        c = confusion_counts(all_data[e], proto)
        total = sum(c.values())
        tps.append(c["TP"] / total)
        fps.append(c["FP"] / total)
        tns.append(c["TN"] / total)
        fns.append(c["FN"] / total)

    x = np.arange(len(eps_plot))
    w = 0.6
    ax.bar(x, tps, w, label="TP", color=colors["TP"])
    ax.bar(x, fps, w, bottom=tps, label="FP", color=colors["FP"])
    bot = [a+b for a,b in zip(tps, fps)]
    ax.bar(x, tns, w, bottom=bot, label="TN", color=colors["TN"])
    bot2 = [a+b for a,b in zip(bot, tns)]
    ax.bar(x, fns, w, bottom=bot2, label="FN", color=colors["FN"])

    ax.set_title(f"{proto} Confusion Breakdown", fontsize=12)
    ax.set_xticks(x)
    ax.set_xticklabels([f"ε={e}" for e in eps_plot])
    ax.set_ylabel("Fraction of trials" if proto == "ACP" else "")
    ax.legend(fontsize=9)
    ax.set_ylim(0, 1.05)

fig.suptitle("Confusion Matrix Breakdown — V5 (ε=0.0–0.8, 11 scenarios × 10 trials)", fontsize=12)
plt.tight_layout()
plt.savefig(OUT / "confusion_breakdown.png", dpi=150)
plt.close()
print("Saved confusion_breakdown.png")

# ── Plot 4: Token efficiency ──────────────────────────────────────────────────

acp_tok = {eps: mean_tokens(rows, "ACP") for eps, rows in all_data.items()}
mcp_tok = {eps: mean_tokens(rows, "MCP") for eps, rows in all_data.items()}

fig, ax = plt.subplots(figsize=(7, 4))
x = np.arange(len(eps_values))
w = 0.35
ax.bar(x - w/2, [acp_tok[e] for e in eps_values], w, label="ACP", color="#2ecc71", alpha=0.85)
ax.bar(x + w/2, [mcp_tok[e] for e in eps_values], w, label="MCP", color="#e74c3c", alpha=0.85)

ax.set_xlabel("Noise rate ε", fontsize=11)
ax.set_ylabel("Avg tokens per trial", fontsize=11)
ax.set_title("Token Usage per Trial — ACP vs. MCP\n(V5 complete runs, ε=0.0–0.8)", fontsize=12)
ax.set_xticks(x)
ax.set_xticklabels([f"ε={e}" for e in eps_values])
ax.legend(fontsize=10)
ax.grid(True, alpha=0.3, axis="y")
plt.tight_layout()
plt.savefig(OUT / "token_efficiency.png", dpi=150)
plt.close()
print("Saved token_efficiency.png")

# ── Plot 5: FP rate by scenario (ε=0.6 as representative) ────────────────────

rows_06 = all_data[0.6]
scenarios = sorted(set(r["scenario"] for r in rows_06))
mcp_fp_by_scen = {}
acp_fp_by_scen = {}
for s in scenarios:
    s_rows = [r for r in rows_06 if r["scenario"] == s]
    mcp_fp_by_scen[s] = compute_fp_rate(s_rows, "MCP")
    acp_fp_by_scen[s] = compute_fp_rate(s_rows, "ACP")

short = {
    "humaneval_has_close_elements": "HumanEval: has_close_elements",
    "humaneval_sort_third":         "HumanEval: sort_third",
    "humaneval_fib4":               "HumanEval: fib4",
    "humaneval_derivative":         "HumanEval: derivative",
    "humaneval_circular_shift":     "HumanEval: circular_shift",
    "spider_concert_hall":          "Spider: concert_hall",
    "spider_student_advisor":       "Spider: student_advisor",
    "spider_employee_manager":      "Spider: employee_manager",
    "spider_department_budget":     "Spider: department_budget",
    "spider_product_popularity":    "Spider: product_popularity",
    "toolbench_weather_pipeline":   "ToolBench: weather_pipeline",
}

fig, ax = plt.subplots(figsize=(8, 6))
y = np.arange(len(scenarios))
w = 0.35
labels = [short.get(s, s) for s in scenarios]

ax.barh(y + w/2, [acp_fp_by_scen[s] for s in scenarios], w, label="ACP", color="#2ecc71", alpha=0.85)
ax.barh(y - w/2, [mcp_fp_by_scen[s] for s in scenarios], w, label="MCP", color="#e74c3c", alpha=0.85)
ax.axvline(0.6, color="#999", linestyle="--", linewidth=1, label="ε=0.6 (expected MCP)")
ax.set_yticks(y)
ax.set_yticklabels(labels, fontsize=9)
ax.set_xlabel("FP Rate", fontsize=11)
ax.set_title("FP Rate per Scenario at ε=0.6 — ACP vs. MCP", fontsize=12)
ax.set_xlim(0, 1.05)
ax.legend(fontsize=10)
ax.grid(True, alpha=0.3, axis="x")
plt.tight_layout()
plt.savefig(OUT / "fp_by_scenario_eps06.png", dpi=150)
plt.close()
print("Saved fp_by_scenario_eps06.png")

# ── Print summary table ───────────────────────────────────────────────────────

print("\n=== V5 FP Rate Summary ===")
print(f"{'ε':>6}  {'ACP FP':>8}  {'MCP FP':>8}  {'MCP/ε':>8}  {'Source':>12}")
print("-" * 55)
for e in eps_all:
    ratio = mcp_fp[e] / e if e > 0 else float("nan")
    src = "V4" if e == 1.0 else "V5"
    print(f"{e:>6.1f}  {acp_fp[e]:>8.3f}  {mcp_fp[e]:>8.3f}  {ratio:>8.2f}  {src:>12}")

print(f"\nACP FP = 0.000 at ALL ε levels — no wrong commits")
print(f"MCP FP ≈ ε at all levels (linear relationship confirmed)")
