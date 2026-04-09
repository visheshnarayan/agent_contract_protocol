"""
run_tests.py

Unified test and benchmark runner for the ACP implementation.

Modes
-----
  unit          Fast protocol-level tests — zero LLM calls (~5s)
  integration   End-to-end tests with a real LLM backend (~2-5 min)
  benchmark     Multi-trial ACP vs MCP performance comparison
  all           unit + integration + benchmark (in that order)

Usage
-----
  # Unit tests only (always safe to run, no API key needed)
  python run_tests.py unit

  # Integration tests against Anthropic
  python run_tests.py integration --backend anthropic

  # Integration tests against local Ollama
  python run_tests.py integration --backend ollama --model llama3.1:8b

  # Benchmark: 3 trials per condition, noise=0.2, Anthropic backend
  python run_tests.py benchmark --trials 3 --noise 0.2 --backend anthropic

  # Full suite
  python run_tests.py all --backend anthropic --trials 3

  # Unit only, verbose pytest output
  python run_tests.py unit --pytest-args "-v -s"
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

ROOT = Path(__file__).parent


# ── Utilities ─────────────────────────────────────────────────────────────────

def _hr(char: str = "-", width: int = 70) -> str:
    return char * width


def _header(title: str) -> None:
    print(f"\n{_hr('=')}")
    print(f"  {title}")
    print(_hr("="))


def _section(title: str) -> None:
    print(f"\n{_hr()}")
    print(f"  {title}")
    print(_hr())


def _ok(msg: str) -> None:
    print(f"  [PASS]  {msg}")


def _fail(msg: str) -> None:
    print(f"  [FAIL]  {msg}", file=sys.stderr)


def _info(msg: str) -> None:
    print(f"  {msg}")


# ── Build backend ─────────────────────────────────────────────────────────────

def _build_backend(args):
    sys.path.insert(0, str(ROOT))
    from acp.backend import BackendConfig

    name     = getattr(args, "backend", "anthropic")
    model    = getattr(args, "model", None)
    base_url = getattr(args, "base_url", None)

    if name == "anthropic":
        return BackendConfig.anthropic(model=model)
    elif name == "ollama":
        return BackendConfig.ollama(
            model=model or "llama3.1:8b",
            base_url=base_url or "http://localhost:11434/v1",
        )
    elif name == "lm_studio":
        return BackendConfig.lm_studio(
            model=model,
            base_url=base_url or "http://localhost:1234/v1",
        )
    else:
        from acp.backend import BackendConfig
        return BackendConfig(
            backend="openai_compatible",
            base_url=base_url or "http://localhost:8080/v1",
            model=model or "local-model",
            api_key="local",
        )


# ── Unit tests ────────────────────────────────────────────────────────────────

def run_unit(extra_pytest_args: list[str]) -> int:
    """
    Run protocol-level unit tests via pytest.
    Zero LLM calls — tests FSM, CCS, NoiseInjector, and session lifecycle
    using deterministic mock agents.
    """
    _header("UNIT TESTS  (no LLM calls)")

    cmd = [
        sys.executable, "-m", "pytest",
        "tests/test_protocol.py",
        "--tb=short",
    ] + extra_pytest_args

    _info(f"Command: {' '.join(cmd)}")
    start = time.time()
    result = subprocess.run(cmd, cwd=ROOT)
    elapsed = time.time() - start

    _info(f"Elapsed: {elapsed:.1f}s")
    if result.returncode == 0:
        _ok("All unit tests passed")
    else:
        _fail("One or more unit tests failed")

    return result.returncode


# ── Integration tests ─────────────────────────────────────────────────────────

def run_integration(args, extra_pytest_args: list[str]) -> int:
    """
    Run end-to-end integration tests with a real LLM backend.
    Covers: clean session, self-correction, hallucinated tool recovery, ACP vs MCP.
    """
    backend_name = getattr(args, "backend", "anthropic")
    model        = getattr(args, "model", None)
    base_url     = getattr(args, "base_url", None)

    _header(f"INTEGRATION TESTS  (backend={backend_name})")

    import os
    if backend_name == "anthropic" and not os.environ.get("ANTHROPIC_API_KEY"):
        _fail("ANTHROPIC_API_KEY is not set. "
              "Use --backend ollama or --backend lm_studio for local inference.")
        return 1

    cmd = [
        sys.executable, "-m", "pytest",
        "tests/test_integration.py",
        "--tb=short",
        "-s",                        # show print() output from tests
        f"--backend={backend_name}",
    ]
    if model:
        cmd.append(f"--model={model}")
    if base_url:
        cmd.append(f"--base-url={base_url}")
    cmd += extra_pytest_args

    _info(f"Command: {' '.join(cmd)}")
    _info("Note: each test makes real LLM calls — expect 30-120s per test.")

    start = time.time()
    result = subprocess.run(cmd, cwd=ROOT)
    elapsed = time.time() - start

    _info(f"Elapsed: {elapsed:.1f}s")
    if result.returncode == 0:
        _ok("All integration tests passed")
    else:
        _fail("One or more integration tests failed")

    return result.returncode


# ── Benchmark ─────────────────────────────────────────────────────────────────

@dataclass
class BenchmarkResult:
    protocol:    str
    scenario:    str
    noise_rate:  float
    num_trials:  int
    tcr:         float          # Task Completion Rate
    avg_steps:   float
    avg_retries: float
    avg_errors:  float
    avg_tokens:  float
    avg_seconds: float
    failures:    list[str] = field(default_factory=list)


def run_benchmark(args) -> int:
    """
    Run multi-trial ACP vs MCP comparison.
    Mirrors the experiment runner but with configurable trial count / noise.
    Prints a summary table and saves results.json.
    """
    backend_name = getattr(args, "backend", "anthropic")
    num_trials   = getattr(args, "trials", 3)
    noise_rate   = getattr(args, "noise", 0.2)
    scenarios_arg = getattr(args, "scenarios", ["product_order_json"])

    _header(f"BENCHMARK  (backend={backend_name}, trials={num_trials}, noise={noise_rate})")

    import os
    if backend_name == "anthropic" and not os.environ.get("ANTHROPIC_API_KEY"):
        _fail("ANTHROPIC_API_KEY not set.")
        return 1

    sys.path.insert(0, str(ROOT))
    backend = _build_backend(args)

    from acp.agents.requesting import RequestingAgent
    from acp.agents.responding import RespondingAgent
    from acp.ccs import CentralContractStore
    from acp.noise.injector import NoiseInjector
    from acp.primitives import SessionState
    from acp.session import ACPSession, SessionConfig
    from baseline.mcp_session import MCPSession
    from scenarios import DATA_TRANSFORM_TASK, PRODUCT_ORDER_TASK, USER_PROFILE_TASK

    scenario_map = {
        "product_order_json": PRODUCT_ORDER_TASK,
        "user_profile_fetch": USER_PROFILE_TASK,
        "data_transform":     DATA_TRANSFORM_TASK,
    }

    # Validate scenario names
    for s in scenarios_arg:
        if s not in scenario_map:
            _fail(f"Unknown scenario '{s}'. "
                  f"Choices: {list(scenario_map.keys())}")
            return 1

    selected_scenarios = [scenario_map[s] for s in scenarios_arg]
    results: list[BenchmarkResult] = []

    total_calls = len(selected_scenarios) * num_trials * 2  # ACP + MCP
    _info(f"Scenarios:     {scenarios_arg}")
    _info(f"Noise rate:    {noise_rate}")
    _info(f"Trials each:   {num_trials}")
    _info(f"Total sessions:{total_calls}  (ACP + MCP per scenario per trial)")

    for scenario in selected_scenarios:
        sname = scenario["name"]

        # ── ACP trials ────────────────────────────────────────────────────────
        _section(f"ACP  |  {sname}")

        acp_steps, acp_retries, acp_errors, acp_tokens, acp_times = [], [], [], [], []
        acp_successes = 0
        acp_failures: list[str] = []

        for t in range(num_trials):
            _info(f"  Trial {t+1}/{num_trials} ...")
            try:
                ccs = CentralContractStore()
                sid = ccs.create_session(sname)
                noise = NoiseInjector(noise_rate=noise_rate, seed=42 + t)
                session = ACPSession(
                    session_id=sid,
                    ccs=ccs,
                    config=SessionConfig(max_retries=3),
                    noise_injector=noise,
                    verbose=False,
                )
                req  = RequestingAgent(backend=backend)
                resp = RespondingAgent(backend=backend)

                t0 = time.time()
                m  = session.run(req, resp, scenario)
                elapsed = time.time() - t0

                acp_steps.append(m.steps)
                acp_retries.append(m.retries)
                acp_errors.append(m.error_objects_issued)
                acp_tokens.append(m.tokens)
                acp_times.append(elapsed)
                if m.success:
                    acp_successes += 1
                    _info(f"    COMMITTED  steps={m.steps} retries={m.retries} "
                          f"tokens={m.tokens} {elapsed:.1f}s")
                else:
                    acp_failures.append(f"trial {t+1}: ABORTED")
                    _info(f"    ABORTED    steps={m.steps} retries={m.retries} "
                          f"tokens={m.tokens} {elapsed:.1f}s")
            except Exception as exc:
                acp_failures.append(f"trial {t+1}: exception — {exc}")
                _fail(f"    Exception in trial {t+1}: {exc}")

        n = max(len(acp_steps), 1)
        results.append(BenchmarkResult(
            protocol="ACP",
            scenario=sname,
            noise_rate=noise_rate,
            num_trials=num_trials,
            tcr=acp_successes / num_trials,
            avg_steps=sum(acp_steps) / n,
            avg_retries=sum(acp_retries) / n,
            avg_errors=sum(acp_errors) / n,
            avg_tokens=sum(acp_tokens) / n,
            avg_seconds=sum(acp_times) / n,
            failures=acp_failures,
        ))

        # ── MCP trials ────────────────────────────────────────────────────────
        _section(f"MCP  |  {sname}")

        mcp_steps, mcp_retries, mcp_tokens, mcp_times = [], [], [], []
        mcp_successes = 0
        mcp_failures: list[str] = []

        for t in range(num_trials):
            _info(f"  Trial {t+1}/{num_trials} ...")
            try:
                noise = NoiseInjector(noise_rate=noise_rate, seed=42 + t)
                mcp = MCPSession(
                    max_retries=3,
                    use_helper_agent=True,
                    noise_injector=noise,
                    backend=backend,
                    verbose=False,
                )
                t0 = time.time()
                r  = mcp.run(scenario)
                elapsed = time.time() - t0
                sm = r.to_session_metrics()

                mcp_steps.append(r.steps)
                mcp_retries.append(r.retries)
                mcp_tokens.append(r.tokens)
                mcp_times.append(elapsed)
                if r.success:
                    mcp_successes += 1
                    _info(f"    SUCCESS  steps={r.steps} retries={r.retries} "
                          f"tokens={r.tokens} {elapsed:.1f}s")
                else:
                    mcp_failures.append(f"trial {t+1}: FAILED")
                    _info(f"    FAILED   steps={r.steps} retries={r.retries} "
                          f"tokens={r.tokens} {elapsed:.1f}s")
            except Exception as exc:
                mcp_failures.append(f"trial {t+1}: exception — {exc}")
                _fail(f"    Exception in trial {t+1}: {exc}")

        n = max(len(mcp_steps), 1)
        results.append(BenchmarkResult(
            protocol="MCP",
            scenario=sname,
            noise_rate=noise_rate,
            num_trials=num_trials,
            tcr=mcp_successes / num_trials,
            avg_steps=sum(mcp_steps) / n,
            avg_retries=sum(mcp_retries) / n,
            avg_errors=0.0,
            avg_tokens=sum(mcp_tokens) / n,
            avg_seconds=sum(mcp_times) / n,
            failures=mcp_failures,
        ))

    # ── Print summary table ───────────────────────────────────────────────────
    _header("BENCHMARK RESULTS")

    col_w = [20, 6, 8, 8, 8, 8, 8, 8]
    headers = ["scenario/protocol", "noise", "TCR", "steps", "retries",
               "err_obj", "tokens", "sec/trial"]
    row_fmt = "  ".join(f"{{:<{w}}}" for w in col_w)

    print("  " + row_fmt.format(*headers))
    print("  " + "  ".join("-" * w for w in col_w))

    prev_scenario = None
    for r in results:
        if prev_scenario and r.scenario != prev_scenario:
            print()
        prev_scenario = r.scenario

        label = f"{r.scenario[:14]}/{r.protocol}"
        print("  " + row_fmt.format(
            label,
            f"{r.noise_rate:.2f}",
            f"{r.tcr:.2f}",
            f"{r.avg_steps:.1f}",
            f"{r.avg_retries:.1f}",
            f"{r.avg_errors:.1f}",
            f"{r.avg_tokens:.0f}",
            f"{r.avg_seconds:.1f}",
        ))

    # TCR delta
    print()
    _info("TCR delta (ACP - MCP) per scenario:")
    acp_by_s = {r.scenario: r for r in results if r.protocol == "ACP"}
    mcp_by_s = {r.scenario: r for r in results if r.protocol == "MCP"}
    for sname in acp_by_s:
        a = acp_by_s[sname].tcr
        m = mcp_by_s.get(sname, None)
        m_tcr = m.tcr if m else float("nan")
        direction = "ACP better" if a > m_tcr else ("MCP better" if m_tcr > a else "tied")
        _info(f"  {sname:<30} ACP={a:.2f}  MCP={m_tcr:.2f}  [{direction}]")

    # Save results.json
    out_path = ROOT / "logs" / "benchmark_results.json"
    out_path.parent.mkdir(exist_ok=True)
    with open(out_path, "w") as f:
        json.dump(
            [
                {
                    "protocol":    r.protocol,
                    "scenario":    r.scenario,
                    "noise_rate":  r.noise_rate,
                    "num_trials":  r.num_trials,
                    "tcr":         r.tcr,
                    "avg_steps":   r.avg_steps,
                    "avg_retries": r.avg_retries,
                    "avg_errors":  r.avg_errors,
                    "avg_tokens":  r.avg_tokens,
                    "avg_seconds": r.avg_seconds,
                    "failures":    r.failures,
                }
                for r in results
            ],
            f,
            indent=2,
        )
    _info(f"\nResults saved to {out_path}")

    any_failures = any(r.failures for r in results)
    return 1 if any_failures else 0


# ── CLI ───────────────────────────────────────────────────────────────────────

def _add_backend_args(p: argparse.ArgumentParser) -> None:
    p.add_argument("--backend",
                   choices=["anthropic", "ollama", "lm_studio", "openai_compatible"],
                   default="anthropic")
    p.add_argument("--model",    default=None,
                   help="Model name (e.g. llama3.1:8b for Ollama)")
    p.add_argument("--base-url", dest="base_url", default=None,
                   help="Override server URL for local backends")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="ACP test and benchmark runner",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    sub = parser.add_subparsers(dest="mode", required=True)

    # unit
    p_unit = sub.add_parser("unit", help="Protocol unit tests — no LLM")
    p_unit.add_argument("--pytest-args", dest="pytest_args", default="",
                        help="Extra args forwarded to pytest (quoted string)")

    # integration
    p_int = sub.add_parser("integration", help="End-to-end tests with real LLM")
    _add_backend_args(p_int)
    p_int.add_argument("--pytest-args", dest="pytest_args", default="",
                       help="Extra args forwarded to pytest")

    # benchmark
    p_bench = sub.add_parser("benchmark", help="Multi-trial ACP vs MCP benchmark")
    _add_backend_args(p_bench)
    p_bench.add_argument("--trials", type=int, default=3,
                         help="Trials per (scenario, protocol) combination")
    p_bench.add_argument("--noise",  type=float, default=0.2,
                         help="Noise injection rate [0.0-1.0]")
    p_bench.add_argument("--scenarios", nargs="+",
                         choices=["product_order_json","user_profile_fetch","data_transform"],
                         default=["product_order_json"],
                         help="Scenarios to benchmark (default: product_order_json)")

    # all
    p_all = sub.add_parser("all", help="unit + integration + benchmark")
    _add_backend_args(p_all)
    p_all.add_argument("--trials", type=int, default=3)
    p_all.add_argument("--noise",  type=float, default=0.2)
    p_all.add_argument("--scenarios", nargs="+",
                       choices=["product_order_json","user_profile_fetch","data_transform"],
                       default=["product_order_json"])
    p_all.add_argument("--pytest-args", dest="pytest_args", default="")

    args = parser.parse_args()

    exit_codes: list[int] = []
    t_start = time.time()

    extra_pytest = args.pytest_args.split() if hasattr(args, "pytest_args") and args.pytest_args else []

    if args.mode == "unit":
        exit_codes.append(run_unit(extra_pytest))

    elif args.mode == "integration":
        exit_codes.append(run_integration(args, extra_pytest))

    elif args.mode == "benchmark":
        exit_codes.append(run_benchmark(args))

    elif args.mode == "all":
        exit_codes.append(run_unit(extra_pytest))
        exit_codes.append(run_integration(args, extra_pytest))
        exit_codes.append(run_benchmark(args))

    # ── Final summary ─────────────────────────────────────────────────────────
    total_elapsed = time.time() - t_start
    _header("SUMMARY")
    _info(f"Total elapsed: {total_elapsed:.1f}s")

    mode_names = {
        "unit":        ["unit"],
        "integration": ["integration"],
        "benchmark":   ["benchmark"],
        "all":         ["unit", "integration", "benchmark"],
    }
    for name, code in zip(mode_names[args.mode], exit_codes):
        if code == 0:
            _ok(name)
        else:
            _fail(name)

    overall = max(exit_codes) if exit_codes else 0
    sys.exit(overall)


if __name__ == "__main__":
    main()
