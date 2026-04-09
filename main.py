"""
main.py

Entry point for the ACP implementation.

Provides three run modes:
  1. demo      — Single ACP session showing the full protocol lifecycle
  2. compare   — Full ACP vs. MCP comparison (replicates Table 1 of the paper)
  3. scenario  — Run a single named scenario with configurable noise

Backend options (pass to any subcommand):
  --backend anthropic          Use Anthropic Claude API (default, needs ANTHROPIC_API_KEY)
  --backend lm_studio          Use LM Studio local server (http://localhost:1234/v1)
  --backend ollama             Use Ollama local server (http://localhost:11434/v1)
  --base-url http://...        Override the server URL for openai_compatible backends
  --model <name>               Override model name (e.g. llama3.1:8b for Ollama)

Examples:
  uv run python main.py demo --backend ollama --model llama3.1:8b
  uv run python main.py demo --backend lm_studio
  uv run python main.py scenario --name user_profile_fetch --noise 0.2 --backend ollama --model mistral
  uv run python main.py compare --trials 3 --backend lm_studio
  uv run python main.py demo                        # Anthropic (needs API key)
"""

from __future__ import annotations

import argparse
import os
import sys


def build_backend(args):
    """Construct a BackendConfig from CLI args."""
    from acp.backend import BackendConfig

    backend_name = getattr(args, "backend", "anthropic")
    base_url = getattr(args, "base_url", None)
    model = getattr(args, "model", None)

    if backend_name == "anthropic":
        return BackendConfig.anthropic(model=model)
    elif backend_name == "lm_studio":
        return BackendConfig.lm_studio(
            model=model,
            base_url=base_url or "http://localhost:1234/v1",
        )
    elif backend_name == "ollama":
        return BackendConfig.ollama(
            model=model or "llama3.1:8b",
            base_url=base_url or "http://localhost:11434/v1",
        )
    else:
        # Generic openai_compatible with explicit URL
        return BackendConfig(
            backend="openai_compatible",
            base_url=base_url or "http://localhost:8080/v1",
            model=model or "local-model",
            api_key="local",
        )


def check_env(args) -> None:
    backend_name = getattr(args, "backend", "anthropic")
    if backend_name == "anthropic" and not os.environ.get("ANTHROPIC_API_KEY"):
        print("ERROR: ANTHROPIC_API_KEY is not set.")
        print("  Set it with:  export ANTHROPIC_API_KEY=sk-ant-...")
        print("  Or use a local backend:  --backend ollama  or  --backend lm_studio")
        sys.exit(1)


def run_demo(args) -> None:
    """Run a single ACP session demonstrating the full protocol lifecycle."""
    from acp.agents.requesting import RequestingAgent
    from acp.agents.responding import RespondingAgent
    from acp.ccs import CentralContractStore
    from acp.logger import RunLogger
    from acp.noise.injector import NoiseInjector
    from acp.session import ACPSession, SessionConfig
    from scenarios.scenario_a import PRODUCT_ORDER_TASK

    backend = build_backend(args)
    noise_rate = getattr(args, "noise", 0.2)
    scenario = PRODUCT_ORDER_TASK

    backend_tag = getattr(args, "backend", "anthropic")
    log_label = f"{scenario['name']}_{backend_tag}_noise{noise_rate:.2f}"

    with RunLogger("demo", log_label) as logger:
        logger.set_metadata(
            backend=str(backend),
            model=backend.resolved_model,
            scenario=scenario["name"],
            noise_rate=noise_rate,
        )

        print("\n" + "=" * 70)
        print("  ACP DEMO — Product Order JSON (Appendix A scenario)")
        print(f"  backend    = {backend}")
        print(f"  noise_rate = {noise_rate}")
        print("=" * 70 + "\n")

        requesting_agent = RequestingAgent(backend=backend, logger=logger)
        responding_agent = RespondingAgent(backend=backend, logger=logger)
        ccs = CentralContractStore()

        noise_injector = NoiseInjector(noise_rate=noise_rate, seed=42)
        session_id = ccs.create_session(scenario["name"])

        session = ACPSession(
            session_id=session_id,
            ccs=ccs,
            config=SessionConfig(max_retries=3),
            noise_injector=noise_injector,
            verbose=True,
            logger=logger,
        )

        metrics = session.run(
            requesting_agent=requesting_agent,
            responding_agent=responding_agent,
            task_spec=scenario,
        )

        print("\n" + "─" * 70)
        print("  SESSION COMPLETE")
        print(f"  Result:          {'COMMITTED ✓' if metrics.success else 'ABORTED ✗'}")
        print(f"  Steps:           {metrics.steps}")
        print(f"  Retries:         {metrics.retries}")
        print(f"  Error Objects:   {metrics.error_objects_issued}")
        print(f"  Tokens Used:     {metrics.tokens}")
        print(f"  Duration:        {metrics.duration_seconds:.1f}s")
        print("─" * 70)

        print("\n  CCS AUDIT TRAIL:")
        import time
        for entry in ccs.get_audit_trail(session_id):
            ts = time.strftime("%H:%M:%S", time.localtime(entry.timestamp))
            print(f"  [{ts}] {entry.event:<25} {entry.state_before.value} → {entry.state_after.value}  {entry.detail}")


def run_compare(args) -> None:
    """Run the full ACP vs. MCP comparison (Table 1 replication)."""
    from experiments.report import export_csv, print_comparison_table, print_summary
    from experiments.runner import ExperimentRunner
    from scenarios import DATA_TRANSFORM_TASK, PRODUCT_ORDER_TASK, USER_PROFILE_TASK
    from acp.logger import RunLogger

    backend = build_backend(args)
    num_trials = getattr(args, "trials", 5)
    noise_rates = [0.0, 0.1, 0.2]
    scenarios = [PRODUCT_ORDER_TASK, USER_PROFILE_TASK, DATA_TRANSFORM_TASK]
    backend_tag = getattr(args, "backend", "anthropic")
    log_label = f"compare_3s_{num_trials}t_{backend_tag}"

    with RunLogger("compare", log_label) as logger:
        logger.set_metadata(
            backend=str(backend),
            model=backend.resolved_model,
            num_trials=num_trials,
            noise_rates=noise_rates,
            scenarios=[s["name"] for s in scenarios],
        )

        print("\n" + "=" * 70)
        print("  ACP vs. MCP COMPARISON")
        print(f"  backend:  {backend}")
        print(f"  Scenarios: {[s['name'] for s in scenarios]}")
        print(f"  Noise rates: {noise_rates}")
        print(f"  Trials per condition: {num_trials}")
        print("=" * 70)

        runner = ExperimentRunner(num_trials=num_trials, verbose=True, backend=backend, logger=logger)
        results = runner.run_comparison(scenarios=scenarios, noise_rates=noise_rates)

        print_comparison_table(results)
        print_summary(results)

        # Save CSV into the log directory
        csv_path = str(logger.run_dir / "results.csv")
        export_csv(results, csv_path)

        # Embed aggregate results in run.json (finalize() called by __exit__)
        import dataclasses
        logger.set_aggregate_results([dataclasses.asdict(r) for r in results])


def run_scenario(args) -> None:
    """Run a single named scenario with configurable parameters."""
    from experiments.report import export_csv, print_comparison_table, print_summary
    from experiments.runner import ExperimentRunner
    from scenarios import DATA_TRANSFORM_TASK, PRODUCT_ORDER_TASK, USER_PROFILE_TASK
    from acp.logger import RunLogger

    scenario_map = {
        "product_order_json": PRODUCT_ORDER_TASK,
        "user_profile_fetch": USER_PROFILE_TASK,
        "data_transform": DATA_TRANSFORM_TASK,
    }

    backend = build_backend(args)
    name = getattr(args, "name", "product_order_json")
    noise = getattr(args, "noise", 0.1)
    trials = getattr(args, "trials", 3)
    backend_tag = getattr(args, "backend", "anthropic")

    scenario = scenario_map.get(name)
    if scenario is None:
        print(f"Unknown scenario '{name}'. Available: {list(scenario_map.keys())}")
        sys.exit(1)

    log_label = f"{name}_noise{noise:.2f}_{trials}t_{backend_tag}"

    with RunLogger("scenario", log_label) as logger:
        logger.set_metadata(
            backend=str(backend),
            model=backend.resolved_model,
            scenario=name,
            noise_rate=noise,
            num_trials=trials,
        )

        print(f"\nRunning scenario '{name}' | noise={noise} | trials={trials} | backend={backend}")

        runner = ExperimentRunner(num_trials=trials, verbose=True, backend=backend, logger=logger)
        results = runner.run_comparison(scenarios=[scenario], noise_rates=[noise])

        print_comparison_table(results)
        print_summary(results)

        csv_path = str(logger.run_dir / "results.csv")
        export_csv(results, csv_path)

        import dataclasses
        logger.set_aggregate_results([dataclasses.asdict(r) for r in results])


# ── Shared backend args (added to every subparser) ───────────────────────────

def add_backend_args(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--backend",
        choices=["anthropic", "lm_studio", "ollama", "openai_compatible"],
        default="anthropic",
        help=(
            "LLM backend to use.\n"
            "  anthropic        — Anthropic Claude API (needs ANTHROPIC_API_KEY)\n"
            "  lm_studio        — LM Studio local server (http://localhost:1234/v1)\n"
            "  ollama           — Ollama local server (http://localhost:11434/v1)\n"
            "  openai_compatible — custom OpenAI-compatible server (set --base-url)"
        ),
    )
    parser.add_argument(
        "--base-url",
        dest="base_url",
        default=None,
        help="Override server URL for local backends (e.g. http://localhost:1234/v1)",
    )
    parser.add_argument(
        "--model",
        default=None,
        help=(
            "Model name to use.\n"
            "  Ollama:    llama3.1:8b | mistral | qwen2.5:7b  (must match `ollama list`)\n"
            "  LM Studio: ignored — uses whichever model is loaded in the UI\n"
            "  Anthropic: claude-sonnet-4-6 (default)"
        ),
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="ACP — Agent Contract Protocol implementation",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # demo
    demo_parser = subparsers.add_parser("demo", help="Run a single ACP demo session")
    demo_parser.add_argument("--noise", type=float, default=0.2, help="Noise rate [0.0-1.0]")
    add_backend_args(demo_parser)

    # compare
    compare_parser = subparsers.add_parser("compare", help="Run full ACP vs MCP comparison")
    compare_parser.add_argument("--trials", type=int, default=5, help="Trials per condition")
    add_backend_args(compare_parser)

    # scenario
    scenario_parser = subparsers.add_parser("scenario", help="Run a single scenario")
    scenario_parser.add_argument(
        "--name", default="product_order_json",
        choices=["product_order_json", "user_profile_fetch", "data_transform"],
    )
    scenario_parser.add_argument("--noise", type=float, default=0.1)
    scenario_parser.add_argument("--trials", type=int, default=3)
    add_backend_args(scenario_parser)

    args = parser.parse_args()
    check_env(args)

    if args.command == "demo":
        run_demo(args)
    elif args.command == "compare":
        run_compare(args)
    elif args.command == "scenario":
        run_scenario(args)


if __name__ == "__main__":
    main()
