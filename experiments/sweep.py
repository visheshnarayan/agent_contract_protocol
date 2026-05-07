"""
experiments/sweep.py

SweepConfig + SweepRunner — orchestrate parameter sweeps over noise rates,
max_retries, and max_negotiation_rounds.

Each parameter combination calls `run_tests.py benchmark` as a subprocess.
All runs in a sweep are grouped under a manifest file:
    logs/sweeps/<sweep_id>/manifest.json

Usage
-----
    from experiments.sweep import SweepConfig, SweepRunner

    config = SweepConfig(
        noise_rates=[0.0, 0.1, 0.2, 0.3, 0.5],
        max_retries_options=[3],
        trials=5,
        backend="anthropic",
        scenarios=["product_order_json", "user_profile_fetch", "data_transform"],
        sweep_label="v1",
    )
    runner = SweepRunner(config)
    manifest_path = runner.run()

CLI
---
    uv run python -m experiments.sweep \\
        --noise-rates 0.0 0.1 0.2 0.3 0.5 \\
        --max-retries 3 5 \\
        --trials 5 \\
        --backend anthropic \\
        --label v1
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Optional

ROOT = Path(__file__).parent.parent
LOGS_DIR = ROOT / "logs"
SWEEPS_DIR = LOGS_DIR / "sweeps"

ALL_SCENARIOS = ["product_order_json", "user_profile_fetch", "data_transform"]


@dataclass
class SweepConfig:
    """
    Defines the parameter space for one sweep.

    A sweep is a Cartesian product of noise_rates × max_retries_options,
    each run with the same fixed params (trials, backend, scenarios).
    """
    noise_rates: list[float] = field(default_factory=lambda: [0.0, 0.1, 0.2, 0.3, 0.5])
    max_retries_options: list[int] = field(default_factory=lambda: [3])
    max_neg_rounds_options: list[int] = field(default_factory=lambda: [3])
    trials: int = 5
    backend: str = "anthropic"
    model: Optional[str] = None
    base_url: Optional[str] = None
    scenarios: list[str] = field(default_factory=lambda: list(ALL_SCENARIOS))
    sweep_label: str = "sweep"

    def cells(self) -> list[dict]:
        """Return all (noise_rate, max_retries, max_neg_rounds) combinations."""
        combos = []
        for nr in self.noise_rates:
            for mr in self.max_retries_options:
                for mn in self.max_neg_rounds_options:
                    combos.append({
                        "noise_rate":      nr,
                        "max_retries":     mr,
                        "max_neg_rounds":  mn,
                    })
        return combos

    def to_dict(self) -> dict:
        return {
            "noise_rates":           self.noise_rates,
            "max_retries_options":   self.max_retries_options,
            "max_neg_rounds_options": self.max_neg_rounds_options,
            "trials":                self.trials,
            "backend":               self.backend,
            "model":                 self.model,
            "base_url":              self.base_url,
            "scenarios":             self.scenarios,
            "sweep_label":           self.sweep_label,
        }


@dataclass
class SweepManifest:
    """
    Tracks all runs in a sweep plus completion state.
    Written to logs/sweeps/<sweep_id>/manifest.json.
    """
    sweep_id: str
    created:  str
    config:   dict
    runs: list[dict] = field(default_factory=list)   # one entry per completed cell
    status: str = "in_progress"                       # "in_progress" | "complete" | "failed"

    def to_dict(self) -> dict:
        return {
            "sweep_id": self.sweep_id,
            "created":  self.created,
            "config":   self.config,
            "runs":     self.runs,
            "status":   self.status,
        }

    def save(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w") as f:
            json.dump(self.to_dict(), f, indent=2)

    @classmethod
    def load(cls, path: Path) -> "SweepManifest":
        with open(path) as f:
            d = json.load(f)
        m = cls(
            sweep_id=d["sweep_id"],
            created=d["created"],
            config=d["config"],
            runs=d.get("runs", []),
            status=d.get("status", "in_progress"),
        )
        return m


class SweepRunner:
    """
    Runs a full parameter sweep by invoking `run_tests.py benchmark` for
    each cell in config.cells().

    Progress is checkpointed to the manifest after each cell — a failed run
    can be resumed by passing resume=True (cells already in the manifest are
    skipped).
    """

    def __init__(self, config: SweepConfig, resume: bool = False) -> None:
        self.config = config
        self.resume = resume

    def run(self) -> Path:
        """
        Execute the sweep. Returns the path to the manifest.json file.
        """
        sweep_id = self._make_sweep_id()
        sweep_dir = SWEEPS_DIR / sweep_id
        sweep_dir.mkdir(parents=True, exist_ok=True)
        manifest_path = sweep_dir / "manifest.json"

        # Resume from existing manifest if requested
        if self.resume and manifest_path.exists():
            manifest = SweepManifest.load(manifest_path)
            done_keys = {
                (r["noise_rate"], r["max_retries"], r["max_neg_rounds"])
                for r in manifest.runs
                if r.get("status") == "ok"
            }
            print(f"\n[sweep] Resuming {sweep_id} — {len(done_keys)} cells already done")
        else:
            manifest = SweepManifest(
                sweep_id=sweep_id,
                created=datetime.now().isoformat(),
                config=self.config.to_dict(),
            )
            done_keys = set()

        cells = self.config.cells()
        total = len(cells)
        print(f"\n{'='*70}")
        print(f"  SWEEP: {sweep_id}")
        print(f"  Cells: {total}  ({len(self.config.noise_rates)} noise × "
              f"{len(self.config.max_retries_options)} max_retries × "
              f"{len(self.config.max_neg_rounds_options)} max_neg_rounds)")
        print(f"  Trials per cell: {self.config.trials}")
        print(f"  Scenarios: {self.config.scenarios}")
        print(f"  Backend: {self.config.backend}")
        print(f"{'='*70}\n")

        for i, cell in enumerate(cells, 1):
            key = (cell["noise_rate"], cell["max_retries"], cell["max_neg_rounds"])
            if key in done_keys:
                print(f"  [skip]  cell {i}/{total} — already done: {key}")
                continue

            print(f"\n  [{i}/{total}]  noise={cell['noise_rate']}  "
                  f"max_retries={cell['max_retries']}  "
                  f"max_neg_rounds={cell['max_neg_rounds']}")

            cell_label = (
                f"{self.config.sweep_label}"
                f"_nr{str(cell['noise_rate']).replace('.', '')}"
                f"_mr{cell['max_retries']}"
                f"_mn{cell['max_neg_rounds']}"
            )

            t0 = time.time()
            run_dir, returncode = self._run_cell(cell, cell_label)
            elapsed = time.time() - t0

            cell_record = {
                "noise_rate":      cell["noise_rate"],
                "max_retries":     cell["max_retries"],
                "max_neg_rounds":  cell["max_neg_rounds"],
                "run_dir":         str(run_dir.relative_to(ROOT)) if run_dir else None,
                "status":          "ok" if returncode == 0 else "failed",
                "elapsed_seconds": round(elapsed, 1),
                "label":           cell_label,
            }
            manifest.runs.append(cell_record)
            manifest.save(manifest_path)

            status_str = "ok" if returncode == 0 else f"FAILED (rc={returncode})"
            print(f"  → {status_str}  {elapsed:.0f}s  run_dir={run_dir.name if run_dir else 'N/A'}")

        manifest.status = "complete" if all(r["status"] == "ok" for r in manifest.runs) else "partial"
        manifest.save(manifest_path)

        print(f"\n{'='*70}")
        print(f"  Sweep complete: {manifest.status.upper()}")
        print(f"  Manifest: {manifest_path.relative_to(ROOT)}")
        n_ok     = sum(1 for r in manifest.runs if r["status"] == "ok")
        n_failed = sum(1 for r in manifest.runs if r["status"] != "ok")
        print(f"  {n_ok} cells OK, {n_failed} cells failed")
        print(f"{'='*70}\n")

        return manifest_path

    # ── Internal ─────────────────────────────────────────────────────────────

    def _make_sweep_id(self) -> str:
        ts = datetime.now().strftime("%Y-%m-%d_%H%M%S")
        return f"{ts}_{self.config.sweep_label}"

    def _run_cell(self, cell: dict, label: str) -> tuple[Optional[Path], int]:
        """
        Invoke `run_tests.py benchmark` for one cell.
        Returns (run_dir, returncode). run_dir is determined by searching for
        the newest run directory with this label after the call completes.
        """
        cmd = [
            sys.executable, str(ROOT / "run_tests.py"), "benchmark",
            "--backend",          self.config.backend,
            "--trials",           str(self.config.trials),
            "--noise",            str(cell["noise_rate"]),
            "--acp-max-retries",  str(cell["max_retries"]),
            "--acp-max-neg-rounds", str(cell["max_neg_rounds"]),
            "--mcp-max-retries",  str(cell["max_retries"]),  # keep symmetric
            "--label",            label,
            "--scenarios",        *self.config.scenarios,
        ]
        if self.config.model:
            cmd += ["--model", self.config.model]
        if self.config.base_url:
            cmd += ["--base-url", self.config.base_url]

        env = os.environ.copy()
        env["PYTHONUNBUFFERED"] = "1"
        result = subprocess.run(cmd, cwd=ROOT, env=env)

        # Find the run directory that was created for this label
        run_dir = self._find_run_dir(label)
        return run_dir, result.returncode

    def _find_run_dir(self, label: str) -> Optional[Path]:
        """Return the most-recently-created run dir whose name ends with label."""
        runs_dir = LOGS_DIR / "runs"
        if not runs_dir.exists():
            return None
        matches = sorted(
            (d for d in runs_dir.iterdir() if d.is_dir() and d.name.endswith(label)),
            key=lambda d: d.stat().st_mtime,
        )
        return matches[-1] if matches else None


# ── CLI ───────────────────────────────────────────────────────────────────────

def _cli() -> None:
    import argparse

    p = argparse.ArgumentParser(
        description="Run a parameter sweep over noise rates and max_retries.",
    )
    p.add_argument("--noise-rates", nargs="+", type=float,
                   default=[0.0, 0.1, 0.2, 0.3, 0.5],
                   metavar="ε", help="Noise rates to sweep (default: 0.0 0.1 0.2 0.3 0.5)")
    p.add_argument("--max-retries", nargs="+", type=int, default=[3],
                   help="ACP/MCP max_retries values (default: 3)")
    p.add_argument("--max-neg-rounds", nargs="+", type=int, default=[3],
                   help="ACP max_negotiation_rounds values (default: 3)")
    p.add_argument("--trials", type=int, default=5,
                   help="Trials per cell (default: 5)")
    p.add_argument("--backend", default="anthropic",
                   choices=["anthropic", "ollama", "lm_studio", "openai_compatible"])
    p.add_argument("--model", default=None)
    p.add_argument("--base-url", dest="base_url", default=None)
    p.add_argument("--scenarios", nargs="+", default=ALL_SCENARIOS,
                   choices=ALL_SCENARIOS)
    p.add_argument("--label", default="sweep",
                   help="Short label for this sweep (default: sweep)")
    p.add_argument("--resume", action="store_true",
                   help="Resume an in-progress sweep of the same label")

    args = p.parse_args()

    config = SweepConfig(
        noise_rates=args.noise_rates,
        max_retries_options=args.max_retries,
        max_neg_rounds_options=args.max_neg_rounds,
        trials=args.trials,
        backend=args.backend,
        model=args.model,
        base_url=args.base_url,
        scenarios=args.scenarios,
        sweep_label=args.label,
    )

    runner = SweepRunner(config, resume=args.resume)
    runner.run()


if __name__ == "__main__":
    _cli()
