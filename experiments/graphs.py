"""
experiments/graphs.py

Graph generation for ACP sweep results.

Reads a sweep manifest (logs/sweeps/<sweep_id>/manifest.json) and produces:
  1. resilience_curve.png    — TCR vs ε, ACP vs MCP, per scenario + mean
  2. token_efficiency.png    — avg_tokens vs ε, ACP vs MCP
  3. step_overhead.png       — avg_steps vs ε, ACP vs MCP
  4. retry_distribution.png  — avg_retries vs ε (ACP only, shows error recovery)
  5. error_recovery.png      — recovery rate (% ErrorObjects leading to success) vs ε
  6. retries_sensitivity.png — TCR vs ε heatmap across max_retries values
                               (only generated if multiple max_retries were swept)

All figures saved to logs/sweeps/<sweep_id>/figures/

Usage
-----
    from experiments.graphs import GraphGenerator
    gen = GraphGenerator("logs/sweeps/2026-04-10_120000_v1/manifest.json")
    gen.generate_all()

CLI
---
    uv run python -m experiments.graphs logs/sweeps/<sweep_id>/manifest.json
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Optional

import matplotlib
matplotlib.use("Agg")  # non-interactive backend for headless runs
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np

ROOT = Path(__file__).parent.parent

# ── Style ─────────────────────────────────────────────────────────────────────

PROTOCOL_STYLE = {
    "ACP": dict(color="#2563EB", linestyle="-",  marker="o", linewidth=2.2, markersize=6),
    "MCP": dict(color="#DC2626", linestyle="--", marker="s", linewidth=2.0, markersize=5),
}
SCENARIO_COLORS = ["#7C3AED", "#059669", "#D97706", "#0891B2"]
FIGURE_SIZE = (7, 4.5)
FIGURE_SIZE_WIDE = (12, 4)

plt.rcParams.update({
    "font.family":      "sans-serif",
    "font.size":        11,
    "axes.spines.top":  False,
    "axes.spines.right": False,
    "axes.grid":        True,
    "grid.alpha":       0.35,
    "grid.linestyle":   "--",
    "legend.framealpha": 0.9,
    "legend.fontsize":  10,
})


# ── Data loading ──────────────────────────────────────────────────────────────

def _load_run_results(run_dir: Path) -> Optional[list[dict]]:
    """Load results.json from a run directory. Returns None if missing."""
    path = ROOT / run_dir / "results.json"
    if not path.exists():
        # try absolute
        path = Path(run_dir) / "results.json"
    if not path.exists():
        return None
    with open(path) as f:
        return json.load(f)


def _load_run_params(run_dir: Path) -> Optional[dict]:
    path = ROOT / run_dir / "params.json"
    if not path.exists():
        path = Path(run_dir) / "params.json"
    if not path.exists():
        return None
    with open(path) as f:
        return json.load(f)


def load_sweep_data(manifest_path: Path) -> dict:
    """
    Load all results for a sweep into a structured dict.

    Returns:
        {
          "manifest": {...},
          "records": [
            {
              "noise_rate": float,
              "max_retries": int,
              "max_neg_rounds": int,
              "protocol": str,
              "scenario": str,
              "tcr": float,
              "avg_steps": float,
              "avg_retries": float,
              "avg_errors": float,
              "avg_tokens": float,
              "avg_seconds": float,
              "trials": [...],
            }, ...
          ]
        }
    """
    with open(manifest_path) as f:
        manifest = json.load(f)

    records = []
    for run in manifest.get("runs", []):
        if run.get("status") != "ok":
            continue
        run_dir_str = run.get("run_dir")
        if not run_dir_str:
            continue

        results = _load_run_results(Path(run_dir_str))
        if not results:
            continue

        for r in results:
            records.append({
                "noise_rate":     run["noise_rate"],
                "max_retries":    run["max_retries"],
                "max_neg_rounds": run["max_neg_rounds"],
                "protocol":       r["protocol"],
                "scenario":       r["scenario"],
                "tcr":            r["tcr"],
                "avg_steps":      r["avg_steps"],
                "avg_retries":    r["avg_retries"],
                "avg_errors":     r.get("avg_errors", 0.0),
                "avg_tokens":     r["avg_tokens"],
                "avg_seconds":    r.get("avg_seconds", 0.0),
                "num_trials":     r["num_trials"],
                "trials":         r.get("trials", []),
            })

    return {"manifest": manifest, "records": records}


def _filter(records, *, protocol=None, scenario=None, max_retries=None):
    out = records
    if protocol:
        out = [r for r in out if r["protocol"] == protocol]
    if scenario:
        out = [r for r in out if r["scenario"] == scenario]
    if max_retries is not None:
        out = [r for r in out if r["max_retries"] == max_retries]
    return out


def _sorted_noise(records) -> list[float]:
    return sorted({r["noise_rate"] for r in records})


def _get_metric(records, noise_rate: float, metric: str) -> Optional[float]:
    matches = [r for r in records if r["noise_rate"] == noise_rate]
    if not matches:
        return None
    return matches[0][metric]


# ── Plots ─────────────────────────────────────────────────────────────────────

class GraphGenerator:
    """
    Generates all standard graphs for a completed sweep.

    Parameters
    ----------
    manifest_path : str or Path
        Path to the sweep's manifest.json
    """

    def __init__(self, manifest_path: str | Path) -> None:
        self.manifest_path = Path(manifest_path)
        self.sweep_dir = self.manifest_path.parent
        self.fig_dir = self.sweep_dir / "figures"
        self.fig_dir.mkdir(exist_ok=True)

        data = load_sweep_data(self.manifest_path)
        self.manifest = data["manifest"]
        self.records = data["records"]
        self.sweep_id = self.manifest.get("sweep_id", self.sweep_dir.name)
        self.scenarios = sorted({r["scenario"] for r in self.records})
        self.noise_rates = _sorted_noise(self.records)
        self.max_retries_vals = sorted({r["max_retries"] for r in self.records})
        self.generated: list[Path] = []

    def generate_all(self) -> list[Path]:
        """Generate all applicable graphs. Returns list of saved file paths."""
        print(f"\n[graphs] Generating figures for sweep: {self.sweep_id}")
        print(f"  Scenarios: {self.scenarios}")
        print(f"  Noise rates: {self.noise_rates}")
        print(f"  Max retries values: {self.max_retries_vals}")
        try:
            fig_dir_display = self.fig_dir.relative_to(ROOT)
        except ValueError:
            fig_dir_display = self.fig_dir.resolve()
        print(f"  Output: {fig_dir_display}\n")

        self.generated = []
        self._plot_resilience_curve()
        self._plot_token_efficiency()
        self._plot_step_overhead()
        self._plot_retry_distribution()
        self._plot_error_recovery()
        if len(self.max_retries_vals) > 1:
            self._plot_retries_sensitivity()

        try:
            fig_dir_display = self.fig_dir.relative_to(ROOT)
        except ValueError:
            fig_dir_display = self.fig_dir.resolve()
        print(f"\n[graphs] {len(self.generated)} figures saved to {fig_dir_display}")
        for p in self.generated:
            print(f"  {p.name}")
        return self.generated

    # ── 1. Resilience curve ───────────────────────────────────────────────────

    def _plot_resilience_curve(self) -> None:
        """TCR vs ε — per scenario + mean, ACP vs MCP side-by-side."""
        n_scen = len(self.scenarios)
        # +1 column for Mean
        ncols = min(n_scen + 1, 4)
        nrows = ((n_scen + 1) + ncols - 1) // ncols
        fig, axes = plt.subplots(nrows, ncols, figsize=(4.5 * ncols, 4 * nrows),
                                 sharey=True, squeeze=False)
        axes_flat = [ax for row in axes for ax in row]

        # Use the first max_retries value for the primary resilience curve
        mr = self.max_retries_vals[0]

        for idx, scenario in enumerate(self.scenarios):
            ax = axes_flat[idx]
            for proto in ["ACP", "MCP"]:
                recs = _filter(self.records, protocol=proto, scenario=scenario, max_retries=mr)
                xs = self.noise_rates
                ys = [_get_metric(recs, ε, "tcr") for ε in xs]
                valid = [(x, y) for x, y in zip(xs, ys) if y is not None]
                if valid:
                    vx, vy = zip(*valid)
                    ax.plot(vx, vy, label=proto, **PROTOCOL_STYLE[proto])

            ax.set_title(scenario.replace("_", "\n"), fontsize=10, pad=6)
            ax.set_xlabel("Noise rate (ε)")
            ax.set_ylabel("TCR" if idx % ncols == 0 else "")
            ax.set_ylim(-0.05, 1.05)
            ax.xaxis.set_major_formatter(mticker.FormatStrFormatter("%.1f"))
            ax.legend()

        # Mean panel
        mean_ax = axes_flat[n_scen]
        for proto in ["ACP", "MCP"]:
            xs = self.noise_rates
            means = []
            for ε in xs:
                vals = [
                    _get_metric(
                        _filter(self.records, protocol=proto, scenario=s, max_retries=mr), ε, "tcr"
                    )
                    for s in self.scenarios
                ]
                vals = [v for v in vals if v is not None]
                means.append(sum(vals) / len(vals) if vals else None)
            valid = [(x, y) for x, y in zip(xs, means) if y is not None]
            if valid:
                vx, vy = zip(*valid)
                mean_ax.plot(vx, vy, label=proto, **PROTOCOL_STYLE[proto])

        mean_ax.set_title("Mean (all scenarios)", fontsize=10, pad=6)
        mean_ax.set_xlabel("Noise rate (ε)")
        mean_ax.set_ylim(-0.05, 1.05)
        mean_ax.xaxis.set_major_formatter(mticker.FormatStrFormatter("%.1f"))
        mean_ax.legend()

        # Hide unused axes
        for ax in axes_flat[n_scen + 1:]:
            ax.set_visible(False)

        fig.suptitle(f"Resilience Curve — TCR vs Noise  [{self.sweep_id}]",
                     fontsize=13, fontweight="bold", y=1.02)
        fig.tight_layout()
        self._save(fig, "resilience_curve.png")

    # ── 2. Token efficiency ───────────────────────────────────────────────────

    def _plot_token_efficiency(self) -> None:
        """avg_tokens vs ε — ACP vs MCP, mean across scenarios."""
        mr = self.max_retries_vals[0]
        fig, (ax_abs, ax_ratio) = plt.subplots(1, 2, figsize=FIGURE_SIZE_WIDE)

        # Absolute tokens
        for proto in ["ACP", "MCP"]:
            xs, ys = [], []
            for ε in self.noise_rates:
                vals = [
                    _get_metric(
                        _filter(self.records, protocol=proto, scenario=s, max_retries=mr), ε, "avg_tokens"
                    )
                    for s in self.scenarios
                ]
                vals = [v for v in vals if v is not None]
                if vals:
                    xs.append(ε)
                    ys.append(sum(vals) / len(vals))
            if xs:
                ax_abs.plot(xs, ys, label=proto, **PROTOCOL_STYLE[proto])

        ax_abs.set_xlabel("Noise rate (ε)")
        ax_abs.set_ylabel("Avg tokens (mean across scenarios)")
        ax_abs.set_title("Token Cost vs Noise")
        ax_abs.legend()

        # MCP / ACP ratio
        acp_map, mcp_map = {}, {}
        for ε in self.noise_rates:
            for s in self.scenarios:
                a = _get_metric(_filter(self.records, protocol="ACP", scenario=s, max_retries=mr), ε, "avg_tokens")
                m = _get_metric(_filter(self.records, protocol="MCP", scenario=s, max_retries=mr), ε, "avg_tokens")
                if a is not None:
                    acp_map.setdefault(ε, []).append(a)
                if m is not None:
                    mcp_map.setdefault(ε, []).append(m)

        xs, ratios = [], []
        for ε in self.noise_rates:
            a_vals = acp_map.get(ε, [])
            m_vals = mcp_map.get(ε, [])
            if a_vals and m_vals:
                mean_a = sum(a_vals) / len(a_vals)
                mean_m = sum(m_vals) / len(m_vals)
                if mean_a > 0:
                    xs.append(ε)
                    ratios.append(mean_m / mean_a)

        if xs:
            ax_ratio.bar(xs, ratios, width=0.04, color="#DC2626", alpha=0.75, label="MCP/ACP ratio")
            ax_ratio.axhline(1.0, color="gray", linestyle=":", linewidth=1)
            ax_ratio.set_xlabel("Noise rate (ε)")
            ax_ratio.set_ylabel("MCP token overhead (×ACP)")
            ax_ratio.set_title("MCP Token Overhead Ratio")
            ax_ratio.legend()

        fig.suptitle(f"Token Efficiency  [{self.sweep_id}]",
                     fontsize=13, fontweight="bold")
        fig.tight_layout()
        self._save(fig, "token_efficiency.png")

    # ── 3. Step overhead ──────────────────────────────────────────────────────

    def _plot_step_overhead(self) -> None:
        """avg_steps vs ε per scenario, ACP vs MCP."""
        mr = self.max_retries_vals[0]
        n_scen = len(self.scenarios)
        ncols = min(n_scen, 3)
        nrows = (n_scen + ncols - 1) // ncols
        fig, axes = plt.subplots(nrows, ncols, figsize=(5 * ncols, 4 * nrows),
                                 sharey=False, squeeze=False)
        axes_flat = [ax for row in axes for ax in row]

        for idx, scenario in enumerate(self.scenarios):
            ax = axes_flat[idx]
            for proto in ["ACP", "MCP"]:
                recs = _filter(self.records, protocol=proto, scenario=scenario, max_retries=mr)
                xs = self.noise_rates
                ys = [_get_metric(recs, ε, "avg_steps") for ε in xs]
                valid = [(x, y) for x, y in zip(xs, ys) if y is not None]
                if valid:
                    vx, vy = zip(*valid)
                    ax.plot(vx, vy, label=proto, **PROTOCOL_STYLE[proto])
            ax.set_title(scenario.replace("_", "\n"), fontsize=10, pad=6)
            ax.set_xlabel("Noise rate (ε)")
            ax.set_ylabel("Avg steps" if idx % ncols == 0 else "")
            ax.legend()

        for ax in axes_flat[n_scen:]:
            ax.set_visible(False)

        fig.suptitle(f"Step Overhead vs Noise  [{self.sweep_id}]",
                     fontsize=13, fontweight="bold", y=1.02)
        fig.tight_layout()
        self._save(fig, "step_overhead.png")

    # ── 4. Retry distribution ─────────────────────────────────────────────────

    def _plot_retry_distribution(self) -> None:
        """ACP avg_retries vs ε, per scenario — shows how hard ACP works to recover."""
        mr = self.max_retries_vals[0]
        fig, ax = plt.subplots(figsize=FIGURE_SIZE)

        xs = np.array(self.noise_rates)
        width = 0.07 / max(len(self.scenarios), 1)

        for i, scenario in enumerate(self.scenarios):
            recs = _filter(self.records, protocol="ACP", scenario=scenario, max_retries=mr)
            ys = [_get_metric(recs, ε, "avg_retries") or 0.0 for ε in xs]
            offset = (i - len(self.scenarios) / 2 + 0.5) * width
            ax.bar(xs + offset, ys, width=width * 0.85,
                   color=SCENARIO_COLORS[i % len(SCENARIO_COLORS)],
                   alpha=0.8, label=scenario.replace("_", " "))

        ax.set_xlabel("Noise rate (ε)")
        ax.set_ylabel("Avg retries (ACP)")
        ax.set_title(f"ACP Retry Count vs Noise  [{self.sweep_id}]", fontweight="bold")
        ax.set_xticks(xs)
        ax.xaxis.set_major_formatter(mticker.FormatStrFormatter("%.2f"))
        ax.axhline(mr, color="gray", linestyle=":", linewidth=1.2, label=f"max_retries={mr}")
        ax.legend()
        fig.tight_layout()
        self._save(fig, "retry_distribution.png")

    # ── 5. Error recovery rate ────────────────────────────────────────────────

    def _plot_error_recovery(self) -> None:
        """
        Of trials where ACP issued ≥1 ErrorObject, what fraction still committed?
        Proxy for: how effective is the structured error → correction loop?
        """
        mr = self.max_retries_vals[0]
        fig, ax = plt.subplots(figsize=FIGURE_SIZE)

        xs = self.noise_rates
        for i, scenario in enumerate(self.scenarios):
            recs = _filter(self.records, protocol="ACP", scenario=scenario, max_retries=mr)
            recovery_rates = []
            for ε in xs:
                eps_recs = [r for r in recs if r["noise_rate"] == ε]
                if not eps_recs:
                    recovery_rates.append(None)
                    continue
                trials = eps_recs[0].get("trials", [])
                # trials with ≥1 retry (proxy for ErrorObject issued)
                error_trials = [t for t in trials if t.get("retries", 0) > 0]
                if not error_trials:
                    recovery_rates.append(None)
                    continue
                recovered = sum(1 for t in error_trials if t.get("success", False))
                recovery_rates.append(recovered / len(error_trials))

            valid = [(x, y) for x, y in zip(xs, recovery_rates) if y is not None]
            if valid:
                vx, vy = zip(*valid)
                ax.plot(vx, vy,
                        color=SCENARIO_COLORS[i % len(SCENARIO_COLORS)],
                        marker="D", linestyle="-", linewidth=2, markersize=7,
                        label=scenario.replace("_", " "))

        ax.set_xlabel("Noise rate (ε)")
        ax.set_ylabel("Recovery rate (success | retry > 0)")
        ax.set_ylim(-0.05, 1.05)
        ax.set_title(f"ACP Error Recovery Rate  [{self.sweep_id}]", fontweight="bold")
        ax.legend()
        fig.tight_layout()
        self._save(fig, "error_recovery.png")

    # ── 6. max_retries sensitivity (multi-retries sweeps only) ────────────────

    def _plot_retries_sensitivity(self) -> None:
        """
        Heatmap: TCR vs (noise_rate × max_retries) for ACP.
        One subplot per scenario.
        """
        n_scen = len(self.scenarios)
        ncols = min(n_scen, 3)
        nrows = (n_scen + ncols - 1) // ncols
        fig, axes = plt.subplots(nrows, ncols, figsize=(5 * ncols, 4 * nrows), squeeze=False)
        axes_flat = [ax for row in axes for ax in row]

        for idx, scenario in enumerate(self.scenarios):
            ax = axes_flat[idx]
            matrix = np.full((len(self.max_retries_vals), len(self.noise_rates)), np.nan)

            for ri, mr in enumerate(self.max_retries_vals):
                for ci, ε in enumerate(self.noise_rates):
                    recs = _filter(self.records, protocol="ACP", scenario=scenario, max_retries=mr)
                    val = _get_metric(recs, ε, "tcr")
                    if val is not None:
                        matrix[ri, ci] = val

            im = ax.imshow(matrix, aspect="auto", cmap="RdYlGn",
                           vmin=0, vmax=1, origin="lower")
            ax.set_xticks(range(len(self.noise_rates)))
            ax.set_xticklabels([f"{ε:.2f}" for ε in self.noise_rates], fontsize=8)
            ax.set_yticks(range(len(self.max_retries_vals)))
            ax.set_yticklabels([str(mr) for mr in self.max_retries_vals])
            ax.set_xlabel("Noise rate (ε)")
            ax.set_ylabel("max_retries" if idx % ncols == 0 else "")
            ax.set_title(scenario.replace("_", "\n"), fontsize=10, pad=6)

            # annotate cells
            for ri in range(len(self.max_retries_vals)):
                for ci in range(len(self.noise_rates)):
                    v = matrix[ri, ci]
                    if not np.isnan(v):
                        ax.text(ci, ri, f"{v:.2f}", ha="center", va="center",
                                fontsize=9, color="black")

            fig.colorbar(im, ax=ax, shrink=0.8)

        for ax in axes_flat[n_scen:]:
            ax.set_visible(False)

        fig.suptitle(f"ACP TCR — max_retries Sensitivity  [{self.sweep_id}]",
                     fontsize=13, fontweight="bold", y=1.02)
        fig.tight_layout()
        self._save(fig, "retries_sensitivity.png")

    # ── Utility ───────────────────────────────────────────────────────────────

    def _save(self, fig: plt.Figure, name: str) -> None:
        path = self.fig_dir / name
        fig.savefig(path, dpi=150, bbox_inches="tight")
        plt.close(fig)
        self.generated.append(path)
        print(f"  [saved] {name}")


# ── CLI ───────────────────────────────────────────────────────────────────────

def _cli() -> None:
    import argparse
    p = argparse.ArgumentParser(description="Generate graphs from a sweep manifest.")
    p.add_argument("manifest", help="Path to logs/sweeps/<sweep_id>/manifest.json")
    args = p.parse_args()
    gen = GraphGenerator(args.manifest)
    gen.generate_all()


if __name__ == "__main__":
    _cli()
