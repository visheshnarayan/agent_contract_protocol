"""
orchestrate.py

Top-level research orchestrator for the ACP experiment loop.

Chains four agents in sequence, iterating until the scientist says stop:

    SweepRunner  →  GraphGenerator  →  ScientistAgent  →  DevlogAgent
         ↑_____________________________|  (next sweep config)

Each iteration:
  1. Run parameter sweep (noise rates × max_retries across all scenarios)
  2. Generate graphs (resilience curve, token efficiency, step overhead, etc.)
  3. ScientistAgent reads results → produces analysis.md + next-sweep recommendation
  4. DevlogAgent commits results to git + appends devlog entry
  5. If scientist says "continue": use recommended params for next iteration

Usage
-----
  # Full noise sweep, 5 trials, up to 3 scientist-guided iterations
  uv run python orchestrate.py sweep \\
    --noise-rates 0.0 0.1 0.2 0.3 0.5 \\
    --trials 5 \\
    --backend anthropic \\
    --label v1 \\
    --iterations 3

  # Quick test: single noise rate, 2 trials
  uv run python orchestrate.py sweep \\
    --noise-rates 0.2 \\
    --trials 2 \\
    --backend lm_studio \\
    --label test \\
    --iterations 1

  # Just generate graphs for an existing sweep
  uv run python orchestrate.py graphs logs/sweeps/2026-04-10_120000_v1/manifest.json

  # Just run scientist analysis on an existing sweep
  uv run python orchestrate.py analyze logs/sweeps/2026-04-10_120000_v1/manifest.json

  # Resume an interrupted sweep
  uv run python orchestrate.py sweep --label v1 --resume --iterations 1

Outputs (per iteration)
-----------------------
  logs/sweeps/<sweep_id>/
    manifest.json          — sweep definition + per-cell run directories
    figures/               — PNG plots (resilience_curve, token_efficiency, ...)
    analysis.md            — ScientistAgent narrative + next-sweep JSON
  devlog/DEV_LOG.md        — appended entry with findings + next action
  git commit               — all artifacts committed
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT))

# Load .env if present (ANTHROPIC_API_KEY etc.)
try:
    from dotenv import load_dotenv
    load_dotenv(ROOT / ".env")
except ImportError:
    pass

ALL_SCENARIOS = [
    # Paper scenarios
    "product_order_json", "user_profile_fetch", "data_transform",
    # Extended
    "code_generation", "sql_generation", "api_composition", "form_filling",
    # Dataset-grounded
    "spider_concert_hall", "spider_student_advisor",
    "humaneval_has_close_elements", "humaneval_sort_third",
    "toolbench_weather_pipeline",
]


# ── Subcommand: sweep ─────────────────────────────────────────────────────────

def cmd_sweep(args) -> None:
    from experiments.sweep import SweepConfig, SweepRunner
    from experiments.graphs import GraphGenerator
    from experiments.scientist import ScientistAgent
    from experiments.devlog import DevlogAgent

    devlog = DevlogAgent(dry_run=args.dry_run)
    if not args.no_scientist:
        scientist_backend = getattr(args, "scientist_backend", None) or args.backend
        if scientist_backend == "anthropic":
            # Always use Sonnet for the scientist — analysis quality matters
            scientist = ScientistAgent(backend="anthropic")
        else:
            # Local backend: use whatever model is loaded
            scientist = ScientistAgent(
                backend="openai_compatible",
                base_url=args.base_url,
            )
    else:
        scientist = None

    # Initial sweep config from CLI args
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

    max_iterations = args.iterations
    current_iteration = 0
    manifest_path = None

    print(f"\n{'='*70}")
    print(f"  ACP RESEARCH ORCHESTRATOR")
    print(f"  Max iterations: {max_iterations}")
    print(f"  Initial noise rates: {config.noise_rates}")
    print(f"  Initial max_retries: {config.max_retries_options}")
    print(f"  Backend: {config.backend}  |  Trials: {config.trials}")
    print(f"  Dry run: {args.dry_run}")
    print(f"{'='*70}\n")

    while current_iteration < max_iterations:
        current_iteration += 1
        iter_label = f"{args.label}_iter{current_iteration}"
        config.sweep_label = iter_label

        print(f"\n{'#'*70}")
        print(f"  ITERATION {current_iteration}/{max_iterations}")
        print(f"  Label: {iter_label}")
        print(f"  noise_rates: {config.noise_rates}")
        print(f"  max_retries: {config.max_retries_options}")
        print(f"{'#'*70}\n")

        # ── Step 1: Run sweep ─────────────────────────────────────────────────
        print(f"[step 1/4] Running sweep...")
        runner = SweepRunner(config, resume=args.resume and current_iteration == 1)
        manifest_path = runner.run()

        # ── Step 2: Generate graphs ───────────────────────────────────────────
        print(f"\n[step 2/4] Generating graphs...")
        gen = GraphGenerator(manifest_path)
        generated_figs = gen.generate_all()

        # ── Step 3: Scientist analysis ────────────────────────────────────────
        rec = None
        if scientist:
            print(f"\n[step 3/4] Running scientist analysis...")
            rec = scientist.analyze(manifest_path)
        else:
            print(f"\n[step 3/4] Scientist skipped (--no-scientist)")

        # ── Step 4: Commit + devlog ───────────────────────────────────────────
        print(f"\n[step 4/4] Committing results + updating devlog...")
        sweep_dir = manifest_path.parent

        devlog.commit_sweep(
            sweep_id=sweep_dir.name,
            manifest_path=manifest_path,
            analysis_path=sweep_dir / "analysis.md" if rec else None,
            figures_dir=sweep_dir / "figures",
            message=f"results: {iter_label} (iter {current_iteration})",
        )

        # Append devlog entry
        devlog_entry = {
            "sweep_id":     sweep_dir.name,
            "iteration":    current_iteration,
            "findings":     rec.key_findings if rec else [],
            "hypotheses":   rec.hypotheses if rec else [],
            "next_action":  (
                _format_next_action(rec) if rec else "Manual review required."
            ),
            "stop_condition": rec.stop_condition if rec else "unknown",
            "figures_dir":  str(sweep_dir / "figures"),
            "impl_changes": rec.impl_suggestions if rec else [],
        }
        devlog.append_devlog_entry(devlog_entry)

        # ── Check stop condition ──────────────────────────────────────────────
        if rec is None:
            print(f"\n[orchestrate] No scientist recommendation — stopping after iteration {current_iteration}")
            break

        print(f"\n[orchestrate] Iteration {current_iteration} complete")
        print(f"  Stop condition: {rec.stop_condition}  |  Confidence: {rec.confidence}")

        if rec.stop_condition in ("sufficient_data", "diminishing_returns"):
            print(f"  Scientist says '{rec.stop_condition}' — ending loop")
            break

        if current_iteration >= max_iterations:
            print(f"  Max iterations ({max_iterations}) reached")
            break

        # ── Update config for next iteration ──────────────────────────────────
        print(f"\n[orchestrate] Updating sweep config from scientist recommendation:")
        print(f"  noise_rates:     {rec.next_noise_rates}")
        print(f"  max_retries:     {rec.next_max_retries}")
        print(f"  max_neg_rounds:  {rec.next_max_neg_rounds}")
        print(f"  trials:          {rec.next_trials}")

        # Safety guardrails — never let the scientist blow up the sweep size
        MAX_CELLS = 20   # total cells = len(noise) * len(retries) * len(neg_rounds)
        proposed_cells = (
            len(rec.next_noise_rates) *
            len(rec.next_max_retries) *
            len(rec.next_max_neg_rounds)
        )
        if proposed_cells > MAX_CELLS:
            print(f"  [guardrail] Scientist proposed {proposed_cells} cells > limit {MAX_CELLS}.")
            print(f"  [guardrail] Truncating noise_rates to first 5 and max_retries to first 2.")
            rec.next_noise_rates    = rec.next_noise_rates[:5]
            rec.next_max_retries    = rec.next_max_retries[:2]
            rec.next_max_neg_rounds = rec.next_max_neg_rounds[:1]

        config.noise_rates = rec.next_noise_rates
        config.max_retries_options = rec.next_max_retries
        config.max_neg_rounds_options = rec.next_max_neg_rounds
        config.trials = rec.next_trials

        # Handle implementation suggestions (create branch if needed)
        if rec.impl_suggestions and not args.no_impl_branches:
            _handle_impl_suggestions(rec, devlog, iter_label)

    print(f"\n{'='*70}")
    print(f"  ORCHESTRATION COMPLETE")
    print(f"  {current_iteration} iteration(s) run")
    if manifest_path:
        print(f"  Last sweep: {manifest_path.parent.relative_to(ROOT)}")
    print(f"{'='*70}\n")


def _format_next_action(rec) -> str:
    lines = [
        f"Run next sweep: noise_rates={rec.next_noise_rates}  "
        f"max_retries={rec.next_max_retries}  trials={rec.next_trials}"
    ]
    if rec.impl_suggestions:
        lines.append("Implementation changes suggested:")
        for s in rec.impl_suggestions:
            lines.append(f"  - {s.get('description', str(s))}")
    return "\n".join(lines)


def _handle_impl_suggestions(rec, devlog, base_label: str) -> None:
    """Create an experiment branch for impl suggestions that are logic/prompt changes."""
    logic_changes = [
        s for s in rec.impl_suggestions
        if s.get("type") in ("logic_change", "prompt_change")
    ]
    if not logic_changes:
        return

    branch_name = f"{base_label}-impl"
    print(f"\n[orchestrate] Impl suggestions detected — creating branch: experiment/{branch_name}")
    print("  Suggestions (apply manually, then resume):")
    for s in logic_changes:
        print(f"    [{s.get('type', 'change')}]  {s.get('description', '')}  → {s.get('file', '')}")

    # Create the branch so it's ready
    created = devlog.create_experiment_branch(branch_name)
    if created:
        # Write a suggestions file for reference
        suggestions_path = ROOT / f"impl_suggestions_{branch_name}.json"
        with open(suggestions_path, "w") as f:
            json.dump(logic_changes, f, indent=2)
        print(f"  Suggestions written to: {suggestions_path.name}")
        print(f"  Apply changes, then run: git add -p && git commit")
        print(f"  Then resume orchestration on this branch.")


# ── Subcommand: graphs ────────────────────────────────────────────────────────

def cmd_graphs(args) -> None:
    from experiments.graphs import GraphGenerator
    gen = GraphGenerator(args.manifest)
    gen.generate_all()


# ── Subcommand: analyze ───────────────────────────────────────────────────────

def cmd_analyze(args) -> None:
    from experiments.scientist import ScientistAgent
    agent = ScientistAgent()
    rec = agent.analyze(args.manifest)
    print(f"\nAnalysis saved to: {rec.analysis_path}")
    print(f"Stop condition: {rec.stop_condition}  |  Confidence: {rec.confidence}")
    if rec.key_findings:
        print("\nKey findings:")
        for f_ in rec.key_findings:
            print(f"  - {f_}")
    if rec.impl_suggestions:
        print("\nImplementation suggestions:")
        for s in rec.impl_suggestions:
            print(f"  [{s.get('type','?')}] {s.get('description','')} → {s.get('file','')}")


# ── Subcommand: status ───────────────────────────────────────────────────────

def cmd_status(args) -> None:
    """
    Show live progress of any in-progress or recently completed sweeps.
    Reads sweep manifests + run directories — no polling, just a snapshot.
    """
    import shutil

    sweeps_dir = ROOT / "logs" / "sweeps"
    runs_dir   = ROOT / "logs" / "runs"

    # ── Active processes ──────────────────────────────────────────────────────
    import subprocess as sp
    proc = sp.run(["pgrep", "-fa", "run_tests.py"], capture_output=True, text=True)
    active_procs = [l for l in proc.stdout.strip().splitlines() if "benchmark" in l]

    print(f"\n{'='*68}")
    print("  ACP RESEARCH LOOP — STATUS")
    print(f"{'='*68}")

    if active_procs:
        print(f"\n  Active processes ({len(active_procs)}):")
        for p in active_procs:
            # Extract noise rate from --noise arg
            parts = p.split()
            noise = next((parts[i+1] for i, t in enumerate(parts) if t == "--noise"), "?")
            label = next((parts[i+1] for i, t in enumerate(parts) if t == "--label"), "?")
            print(f"    running  noise={noise}  label={label}")
    else:
        print("\n  No active benchmark processes.")

    # ── Sweeps ────────────────────────────────────────────────────────────────
    if not sweeps_dir.exists():
        print("\n  No sweeps directory found.")
        return

    sweep_dirs = sorted(sweeps_dir.iterdir(), key=lambda d: d.stat().st_mtime, reverse=True)
    if not sweep_dirs:
        print("\n  No sweeps found.")
        return

    n_show = args.n if hasattr(args, "n") else 3
    print(f"\n  Recent sweeps (last {n_show}):")

    for sweep_dir in sweep_dirs[:n_show]:
        manifest_path = sweep_dir / "manifest.json"
        if not manifest_path.exists():
            print(f"\n  {sweep_dir.name}  (no manifest)")
            continue

        with open(manifest_path) as f:
            manifest = json.load(f)

        runs      = manifest.get("runs", [])
        n_total   = len(runs)
        n_ok      = sum(1 for r in runs if r.get("status") == "ok")
        n_failed  = sum(1 for r in runs if r.get("status") == "failed")
        n_pending = n_total - n_ok - n_failed
        sweep_status = manifest.get("status", "unknown")
        cfg = manifest.get("config", {})

        bar_width = 30
        filled = int(bar_width * n_ok / n_total) if n_total else 0
        bar = "█" * filled + "░" * (bar_width - filled)

        print(f"\n  ┌─ {sweep_dir.name}")
        print(f"  │  Status : {sweep_status}  [{bar}] {n_ok}/{n_total} cells")
        if n_failed:
            print(f"  │  Failed : {n_failed} cell(s)")
        print(f"  │  Params : noise={cfg.get('noise_rates')}  "
              f"max_retries={cfg.get('max_retries_options')}  "
              f"trials={cfg.get('trials')}  backend={cfg.get('backend')}")

        # Show each cell
        for r in runs:
            cell_status = r.get("status", "?")
            icon = "✓" if cell_status == "ok" else ("✗" if cell_status == "failed" else "…")
            run_dir_str = r.get("run_dir", "")
            # Check if results.json exists to know if it's truly done
            results_done = ""
            if run_dir_str:
                rpath = ROOT / run_dir_str / "results.json"
                results_done = " results.json ✓" if rpath.exists() else " (running…)"
            elapsed = f"  {r['elapsed_seconds']:.0f}s" if r.get("elapsed_seconds") else ""
            print(f"  │    {icon}  noise={r['noise_rate']:.2f}  "
                  f"mr={r['max_retries']}  mn={r['max_neg_rounds']}"
                  f"{elapsed}{results_done}")

        # Figures
        figs_dir = sweep_dir / "figures"
        if figs_dir.exists():
            figs = list(figs_dir.glob("*.png"))
            print(f"  │  Figures: {len(figs)} PNG(s) in {figs_dir.relative_to(ROOT)}")
        else:
            print(f"  │  Figures: not yet generated")

        # Analysis
        analysis = sweep_dir / "analysis.md"
        print(f"  │  Analysis: {'✓ ' + str(analysis.relative_to(ROOT)) if analysis.exists() else 'not yet run'}")
        print(f"  └─")

    # ── Log tail ──────────────────────────────────────────────────────────────
    log_path = ROOT / "logs" / "orchestrate_v1.log"
    if log_path.exists() and log_path.stat().st_size > 0:
        print(f"\n  Last 15 lines of orchestrate_v1.log:")
        print(f"  {'-'*60}")
        lines = log_path.read_text().splitlines()
        for line in lines[-15:]:
            print(f"  {line}")
    else:
        print(f"\n  Log file empty or not found (output may be buffered).")
        print(f"  Tip: next run uses PYTHONUNBUFFERED=1 — log will stream in real time.")

    print(f"\n{'='*68}\n")


# ── Subcommand: graphs-from-runs ──────────────────────────────────────────────

def cmd_graphs_from_runs(args) -> None:
    """
    Build a synthetic sweep manifest from existing run directories and generate graphs.
    Useful for visualizing results from runs that were not part of a formal sweep.
    """
    import re
    from datetime import datetime
    from experiments.graphs import GraphGenerator

    runs_dir = ROOT / "logs" / "runs"
    sweep_label = args.label or "ad-hoc"
    sweep_id = f"{datetime.now().strftime('%Y-%m-%d_%H%M%S')}_{sweep_label}"
    sweep_dir = ROOT / "logs" / "sweeps" / sweep_id
    sweep_dir.mkdir(parents=True, exist_ok=True)

    run_dirs = [d for d in runs_dir.iterdir() if d.is_dir()]
    if args.pattern:
        run_dirs = [d for d in run_dirs if args.pattern in d.name]
    run_dirs = sorted(run_dirs, key=lambda d: d.stat().st_mtime)

    if not run_dirs:
        print(f"No run directories found matching pattern: {args.pattern!r}")
        return

    runs_list = []
    for run_dir in run_dirs:
        params_path = run_dir / "params.json"
        results_path = run_dir / "results.json"
        if not params_path.exists() or not results_path.exists():
            continue
        with open(params_path) as f:
            params = json.load(f)
        runs_list.append({
            "noise_rate":     params.get("noise_rate", 0.0),
            "max_retries":    params.get("acp_max_retries", 3),
            "max_neg_rounds": params.get("acp_max_negotiation_rounds", 3),
            "run_dir":        str(run_dir.relative_to(ROOT)),
            "status":         "ok",
            "label":          run_dir.name,
        })

    if not runs_list:
        print("No valid run directories with params.json + results.json found.")
        return

    # Build unique swept ranges from the runs
    noise_rates = sorted({r["noise_rate"] for r in runs_list})
    max_retries_vals = sorted({r["max_retries"] for r in runs_list})

    manifest = {
        "sweep_id": sweep_id,
        "created":  datetime.now().isoformat(),
        "config": {
            "noise_rates":           noise_rates,
            "max_retries_options":   max_retries_vals,
            "max_neg_rounds_options": sorted({r["max_neg_rounds"] for r in runs_list}),
            "trials":                "varies",
            "backend":               "varies",
            "scenarios":             ALL_SCENARIOS,
            "sweep_label":           sweep_label,
        },
        "runs":   runs_list,
        "status": "complete",
    }

    manifest_path = sweep_dir / "manifest.json"
    with open(manifest_path, "w") as f:
        json.dump(manifest, f, indent=2)

    print(f"[graphs-from-runs] Built manifest from {len(runs_list)} run directories")
    print(f"  noise_rates: {noise_rates}")
    print(f"  max_retries: {max_retries_vals}")

    gen = GraphGenerator(manifest_path)
    gen.generate_all()


# ── CLI ───────────────────────────────────────────────────────────────────────

def _add_backend_args(p: argparse.ArgumentParser) -> None:
    p.add_argument("--backend", default="anthropic",
                   choices=["anthropic", "ollama", "lm_studio", "openai_compatible"])
    p.add_argument("--model",    default=None,
                   help="Model name (e.g. llama3.1:8b for Ollama)")
    p.add_argument("--base-url", dest="base_url", default=None,
                   help="Override server URL for local backends")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="ACP research orchestrator",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    sub = parser.add_subparsers(dest="command", required=True)

    # ── sweep ─────────────────────────────────────────────────────────────────
    p_sweep = sub.add_parser("sweep", help="Run full research loop: sweep → graphs → scientist → commit")
    _add_backend_args(p_sweep)
    p_sweep.add_argument("--noise-rates", dest="noise_rates", nargs="+", type=float,
                         default=[0.0, 0.1, 0.2, 0.3, 0.5],
                         metavar="ε", help="Initial noise rates (default: 0.0 0.1 0.2 0.3 0.5)")
    p_sweep.add_argument("--max-retries", dest="max_retries", nargs="+", type=int,
                         default=[3], help="ACP/MCP max_retries values (default: 3)")
    p_sweep.add_argument("--max-neg-rounds", dest="max_neg_rounds", nargs="+", type=int,
                         default=[3], help="ACP max_negotiation_rounds values (default: 3)")
    p_sweep.add_argument("--trials", type=int, default=5,
                         help="Trials per cell (default: 5)")
    p_sweep.add_argument("--scenarios", nargs="+", default=ALL_SCENARIOS[:3],
                         choices=ALL_SCENARIOS,
                         help="Scenarios to run (default: 3 paper scenarios)")
    p_sweep.add_argument("--label", default="sweep",
                         help="Label for this sweep series (default: sweep)")
    p_sweep.add_argument("--iterations", type=int, default=3,
                         help="Max scientist-guided iterations (default: 3)")
    p_sweep.add_argument("--resume", action="store_true",
                         help="Resume first iteration if interrupted")
    p_sweep.add_argument("--no-scientist", action="store_true",
                         help="Skip scientist analysis (just sweep + graphs + commit)")
    p_sweep.add_argument("--scientist-backend", dest="scientist_backend", default=None,
                         choices=["anthropic", "lm_studio", "ollama", "openai_compatible"],
                         help="Backend for ScientistAgent (defaults to --backend). "
                              "Use 'anthropic' to route scientist through Claude even when "
                              "experiments use lm_studio.")
    p_sweep.add_argument("--no-impl-branches", action="store_true",
                         help="Don't create git branches for impl suggestions")
    p_sweep.add_argument("--dry-run", action="store_true",
                         help="Print git commands but do not execute them")

    # ── graphs ────────────────────────────────────────────────────────────────
    p_graphs = sub.add_parser("graphs", help="Generate graphs for an existing sweep manifest")
    p_graphs.add_argument("manifest", help="Path to manifest.json")

    # ── analyze ───────────────────────────────────────────────────────────────
    p_analyze = sub.add_parser("analyze", help="Run scientist analysis on an existing sweep")
    p_analyze.add_argument("manifest", help="Path to manifest.json")

    # ── status ───────────────────────────────────────────────────────────────
    p_status = sub.add_parser("status", help="Show progress of active/recent sweeps")
    p_status.add_argument("-n", type=int, default=3,
                          help="Number of recent sweeps to show (default: 3)")

    # ── graphs-from-runs ──────────────────────────────────────────────────────
    p_gfr = sub.add_parser("graphs-from-runs",
                            help="Build graphs from existing run directories (no formal sweep needed)")
    p_gfr.add_argument("--pattern", default=None,
                        help="Filter run dirs by name substring")
    p_gfr.add_argument("--label", default="ad-hoc",
                        help="Label for the synthetic sweep")

    args = parser.parse_args()

    if args.command == "sweep":
        cmd_sweep(args)
    elif args.command == "graphs":
        cmd_graphs(args)
    elif args.command == "analyze":
        cmd_analyze(args)
    elif args.command == "status":
        cmd_status(args)
    elif args.command == "graphs-from-runs":
        cmd_graphs_from_runs(args)


if __name__ == "__main__":
    main()
