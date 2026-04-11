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

  # Benchmark: 3 trials, noise=0.2, label for tracking
  python run_tests.py benchmark --trials 3 --noise 0.2 --backend lm_studio --label prompt-fix

  # Full suite
  python run_tests.py all --backend anthropic --trials 3

  # Unit only, verbose pytest output
  python run_tests.py unit --pytest-args "-v -s"

Benchmark output layout
-----------------------
  logs/
    runs/
      <YYYY-MM-DD_HHMMSS>_<label>/
        params.json    — all parameters used for this run
        results.json   — raw per-scenario/protocol aggregated data
        summary.md     — auto-generated markdown table + TCR delta
    index.md           — one-line per run index, updated after every benchmark
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Optional

ROOT = Path(__file__).parent
LOGS_DIR = ROOT / "logs"
RUNS_DIR = LOGS_DIR / "runs"
INDEX_PATH = LOGS_DIR / "index.md"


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
class TrialRecord:
    """Per-trial data including whether noise actually fired."""
    trial:       int
    success:     bool
    corruptions: int    # noise._corruption_count for this trial
    steps:       int
    retries:     int
    tokens:      int
    seconds:     float

    @property
    def noise_hit(self) -> bool:
        return self.corruptions > 0

    def to_dict(self) -> dict:
        return {
            "trial":       self.trial,
            "success":     self.success,
            "noise_hit":   self.noise_hit,
            "corruptions": self.corruptions,
            "steps":       self.steps,
            "retries":     self.retries,
            "tokens":      self.tokens,
            "seconds":     round(self.seconds, 2),
        }


@dataclass
class BenchmarkResult:
    protocol:    str
    scenario:    str
    noise_rate:  float
    num_trials:  int
    tcr:         float          # overall Task Completion Rate
    avg_steps:   float
    avg_retries: float
    avg_errors:  float
    avg_tokens:  float
    avg_seconds: float
    trials:      list[TrialRecord] = field(default_factory=list)
    failures:    list[str] = field(default_factory=list)

    @property
    def tcr_noise_hit(self) -> Optional[float]:
        """TCR among trials where noise actually fired."""
        hit = [t for t in self.trials if t.noise_hit]
        return sum(t.success for t in hit) / len(hit) if hit else None

    @property
    def tcr_noise_clean(self) -> Optional[float]:
        """TCR among trials where noise did NOT fire."""
        clean = [t for t in self.trials if not t.noise_hit]
        return sum(t.success for t in clean) / len(clean) if clean else None

    @property
    def noise_hit_count(self) -> int:
        return sum(1 for t in self.trials if t.noise_hit)

    def to_dict(self) -> dict:
        return {
            "protocol":        self.protocol,
            "scenario":        self.scenario,
            "noise_rate":      self.noise_rate,
            "num_trials":      self.num_trials,
            "tcr":             self.tcr,
            "tcr_noise_hit":   self.tcr_noise_hit,
            "tcr_noise_clean": self.tcr_noise_clean,
            "noise_hit_count": self.noise_hit_count,
            "avg_steps":       self.avg_steps,
            "avg_retries":     self.avg_retries,
            "avg_errors":      self.avg_errors,
            "avg_tokens":      self.avg_tokens,
            "avg_seconds":     self.avg_seconds,
            "failures":        self.failures,
            "trials":          [t.to_dict() for t in self.trials],
        }


def _make_run_dir(label: Optional[str]) -> Path:
    """Create and return a timestamped run directory under logs/runs/."""
    ts = datetime.now().strftime("%Y-%m-%d_%H%M%S")
    slug = f"{ts}_{label}" if label else ts
    run_dir = RUNS_DIR / slug
    run_dir.mkdir(parents=True, exist_ok=True)
    return run_dir


def _save_params(run_dir: Path, args, scenarios_arg: list[str]) -> None:
    """Write params.json to the run directory."""
    params = {
        "run_id":                  run_dir.name,
        "date":                    datetime.now().strftime("%Y-%m-%d"),
        "time":                    datetime.now().strftime("%H:%M:%S"),
        "label":                   getattr(args, "label", None),
        "backend":                 getattr(args, "backend", "anthropic"),
        "model":                   getattr(args, "model", None),
        "base_url":                getattr(args, "base_url", None),
        "trials":                  getattr(args, "trials", 3),
        "noise_rate":              getattr(args, "noise", 0.2),
        "noise_seed_base":         42,
        "acp_max_retries":         3,
        "acp_max_negotiation_rounds": 3,
        "mcp_max_retries":         3,
        "mcp_helper_agent":        True,
        "scenarios":               scenarios_arg,
    }
    with open(run_dir / "params.json", "w") as f:
        json.dump(params, f, indent=2)


def _save_results(run_dir: Path, results: list[BenchmarkResult]) -> None:
    """Write results.json to the run directory."""
    with open(run_dir / "results.json", "w") as f:
        json.dump([r.to_dict() for r in results], f, indent=2)


def _save_summary(run_dir: Path, results: list[BenchmarkResult], params: dict) -> None:
    """Auto-generate summary.md for this run."""
    acp_by_s = {r.scenario: r for r in results if r.protocol == "ACP"}
    mcp_by_s = {r.scenario: r for r in results if r.protocol == "MCP"}
    scenarios = list(acp_by_s.keys())

    lines = []
    lines.append(f"# Benchmark Run: {run_dir.name}")
    lines.append("")

    # ── Parameters ────────────────────────────────────────────────────────────
    lines.append("## Parameters")
    lines.append("")
    lines.append("| Parameter | Value |")
    lines.append("|---|---|")
    lines.append(f"| Run ID | `{params['run_id']}` |")
    lines.append(f"| Date / Time | {params['date']} {params['time']} |")
    lines.append(f"| Label | {params.get('label') or '—'} |")
    lines.append(f"| Backend | {params['backend']} |")
    lines.append(f"| Model | {params.get('model') or 'backend default'} |")
    lines.append(f"| Trials per (scenario × protocol) | {params['trials']} |")
    lines.append(f"| Noise rate (ε) | {params['noise_rate']} |")
    lines.append(f"| Noise seed base | {params['noise_seed_base']} (seed = base + trial_index) |")
    lines.append(f"| ACP max retries | {params['acp_max_retries']} |")
    lines.append(f"| ACP max negotiation rounds | {params['acp_max_negotiation_rounds']} |")
    lines.append(f"| MCP max retries | {params['mcp_max_retries']} |")
    lines.append(f"| MCP helper agent | {params['mcp_helper_agent']} |")
    lines.append(f"| Scenarios | {', '.join(f'`{s}`' for s in params['scenarios'])} |")
    lines.append("")

    # ── TCR Summary ───────────────────────────────────────────────────────────
    lines.append("## Task Completion Rate (TCR) — Overall")
    lines.append("")
    lines.append("| Scenario | ACP TCR | MCP TCR | Δ (ACP − MCP) | Winner |")
    lines.append("|---|---|---|---|---|")

    mean_acp, mean_mcp = 0.0, 0.0
    for s in scenarios:
        a = acp_by_s[s].tcr
        m = mcp_by_s[s].tcr if s in mcp_by_s else float("nan")
        delta = a - m
        winner = "**ACP**" if a > m else ("**MCP**" if m > a else "Tied")
        lines.append(f"| `{s}` | {a:.2f} | {m:.2f} | {delta:+.2f} | {winner} |")
        mean_acp += a
        mean_mcp += m

    n_s = len(scenarios)
    if n_s:
        mean_acp /= n_s
        mean_mcp /= n_s
        lines.append(f"| **Mean** | **{mean_acp:.2f}** | **{mean_mcp:.2f}** | **{mean_acp - mean_mcp:+.2f}** | |")
    lines.append("")

    # ── Noise-Conditioned TCR ─────────────────────────────────────────────────
    lines.append("## Noise-Conditioned TCR")
    lines.append("")
    lines.append(
        "TCR split by whether noise actually fired in that trial. "
        "`noise_hit` = ≥1 corruption injected; `noise_clean` = no corruption fired."
    )
    lines.append("")
    lines.append("| Scenario | Protocol | Trials | Noise Hit | Noise Clean | TCR (noise hit) | TCR (noise clean) |")
    lines.append("|---|---|---|---|---|---|---|")

    for s in scenarios:
        for proto, row_dict in [("ACP", acp_by_s), ("MCP", mcp_by_s)]:
            if s not in row_dict:
                continue
            r = row_dict[s]
            n_hit   = r.noise_hit_count
            n_clean = r.num_trials - n_hit
            tcr_h   = f"{r.tcr_noise_hit:.2f}"   if r.tcr_noise_hit   is not None else "—"
            tcr_c   = f"{r.tcr_noise_clean:.2f}" if r.tcr_noise_clean is not None else "—"
            lines.append(
                f"| `{s}` | {proto} | {r.num_trials} | {n_hit} | {n_clean} "
                f"| {tcr_h} | {tcr_c} |"
            )
    lines.append("")

    # ── Full Metrics ──────────────────────────────────────────────────────────
    lines.append("## Full Metrics")
    lines.append("")
    lines.append("| Scenario | Protocol | TCR | Avg Steps | Avg Retries | Avg ErrorObjs | Avg Tokens | Avg Sec/Trial |")
    lines.append("|---|---|---|---|---|---|---|---|")

    for s in scenarios:
        for proto, row_dict in [("ACP", acp_by_s), ("MCP", mcp_by_s)]:
            if s not in row_dict:
                continue
            r = row_dict[s]
            err = f"{r.avg_errors:.1f}" if proto == "ACP" else "—"
            lines.append(
                f"| `{s}` | {proto} | {r.tcr:.2f} | {r.avg_steps:.1f} | "
                f"{r.avg_retries:.1f} | {err} | {r.avg_tokens:.0f} | {r.avg_seconds:.1f} |"
            )
    lines.append("")

    # ── Token Efficiency ──────────────────────────────────────────────────────
    lines.append("## Token Efficiency")
    lines.append("")
    lines.append("| Scenario | ACP Tokens | MCP Tokens | MCP overhead |")
    lines.append("|---|---|---|---|")

    total_acp_tok, total_mcp_tok = 0.0, 0.0
    for s in scenarios:
        if s not in acp_by_s or s not in mcp_by_s:
            continue
        a_tok = acp_by_s[s].avg_tokens
        m_tok = mcp_by_s[s].avg_tokens
        ratio = m_tok / a_tok if a_tok > 0 else float("nan")
        lines.append(f"| `{s}` | {a_tok:.0f} | {m_tok:.0f} | {ratio:.1f}× |")
        total_acp_tok += a_tok
        total_mcp_tok += m_tok

    if n_s:
        mean_ratio = (total_mcp_tok / total_acp_tok) if total_acp_tok > 0 else float("nan")
        lines.append(
            f"| **Mean** | **{total_acp_tok/n_s:.0f}** | **{total_mcp_tok/n_s:.0f}** | **{mean_ratio:.1f}×** |"
        )
    lines.append("")

    # ── Per-Trial Log ─────────────────────────────────────────────────────────
    lines.append("## Per-Trial Log")
    lines.append("")
    lines.append("Each row is one session. `noise` = corruptions injected that trial.")
    lines.append("")

    for s in scenarios:
        for proto, row_dict in [("ACP", acp_by_s), ("MCP", mcp_by_s)]:
            if s not in row_dict:
                continue
            r = row_dict[s]
            if not r.trials:
                continue
            lines.append(f"### {s} / {proto}")
            lines.append("")
            lines.append("| Trial | Outcome | Noise | Steps | Retries | Tokens | Sec |")
            lines.append("|---|---|---|---|---|---|---|")
            for t in r.trials:
                outcome = "PASS" if t.success else "FAIL"
                noise_cell = f"×{t.corruptions}" if t.noise_hit else "—"
                lines.append(
                    f"| {t.trial} | {outcome} | {noise_cell} "
                    f"| {t.steps} | {t.retries} | {t.tokens} | {t.seconds:.1f} |"
                )
            lines.append("")

    # ── Failure Detail ────────────────────────────────────────────────────────
    any_failures = any(r.failures for r in results)
    if any_failures:
        lines.append("## Failures")
        lines.append("")
        for r in results:
            if r.failures:
                lines.append(f"**{r.scenario} / {r.protocol}**")
                for f in r.failures:
                    lines.append(f"- {f}")
                lines.append("")

    with open(run_dir / "summary.md", "w") as f:
        f.write("\n".join(lines) + "\n")


def _update_index(run_dir: Path, results: list[BenchmarkResult], params: dict) -> None:
    """Append a one-line entry to logs/index.md."""
    acp_by_s = {r.scenario: r for r in results if r.protocol == "ACP"}
    mcp_by_s = {r.scenario: r for r in results if r.protocol == "MCP"}
    scenarios = list(acp_by_s.keys())

    mean_acp = sum(acp_by_s[s].tcr for s in scenarios) / len(scenarios) if scenarios else 0.0
    mean_mcp = sum(mcp_by_s[s].tcr for s in scenarios if s in mcp_by_s) / len(scenarios) if scenarios else 0.0

    rel_path = run_dir.relative_to(LOGS_DIR)

    # Build header if file doesn't exist or is empty
    header_needed = not INDEX_PATH.exists() or INDEX_PATH.stat().st_size == 0
    with open(INDEX_PATH, "a") as f:
        if header_needed:
            f.write("# Benchmark Run Index\n\n")
            f.write("| Run ID | Date | Label | N | ε | Backend | Scenarios | ACP TCR | MCP TCR | Δ | Summary |\n")
            f.write("|---|---|---|---|---|---|---|---|---|---|---|\n")

        scenario_short = ", ".join(s.replace("_", "-") for s in params["scenarios"])
        delta = mean_acp - mean_mcp
        f.write(
            f"| `{run_dir.name}` | {params['date']} | {params.get('label') or '—'} "
            f"| {params['trials']} | {params['noise_rate']} | {params['backend']} "
            f"| {scenario_short} "
            f"| {mean_acp:.2f} | {mean_mcp:.2f} | {delta:+.2f} "
            f"| [summary]({rel_path}/summary.md) |\n"
        )


def run_benchmark(args) -> int:
    """
    Run multi-trial ACP vs MCP comparison.
    Results are written to a timestamped directory under logs/runs/.
    logs/index.md is updated with a one-line entry for this run.
    """
    backend_name     = getattr(args, "backend", "anthropic")
    num_trials       = getattr(args, "trials", 3)
    noise_rate       = getattr(args, "noise", 0.2)
    scenarios_arg    = getattr(args, "scenarios", ["product_order_json"])
    label            = getattr(args, "label", None)
    acp_max_retries  = getattr(args, "acp_max_retries", 3)
    acp_max_neg      = getattr(args, "acp_max_neg_rounds", 3)
    mcp_max_retries  = getattr(args, "mcp_max_retries", 3)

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
    from acp.session import ACPSession, SessionConfig
    from baseline.mcp_session import MCPSession
    from scenarios import ALL_SCENARIOS as _all_scenarios_unused  # noqa: F401

    from scenarios import ALL_SCENARIOS as scenario_map

    for s in scenarios_arg:
        if s not in scenario_map:
            _fail(f"Unknown scenario '{s}'. Choices: {list(scenario_map.keys())}")
            return 1

    selected_scenarios = [scenario_map[s] for s in scenarios_arg]
    results: list[BenchmarkResult] = []

    # Create run directory and save params up front
    run_dir = _make_run_dir(label)
    params = {
        "run_id":                     run_dir.name,
        "date":                       datetime.now().strftime("%Y-%m-%d"),
        "time":                       datetime.now().strftime("%H:%M:%S"),
        "label":                      label,
        "backend":                    backend_name,
        "model":                      getattr(args, "model", None),
        "base_url":                   getattr(args, "base_url", None),
        "trials":                     num_trials,
        "noise_rate":                 noise_rate,
        "noise_seed_base":            42,
        "acp_max_retries":            acp_max_retries,
        "acp_max_negotiation_rounds": acp_max_neg,
        "mcp_max_retries":            mcp_max_retries,
        "mcp_helper_agent":           True,
        "scenarios":                  scenarios_arg,
    }
    _save_params(run_dir, args, scenarios_arg)

    total_calls = len(selected_scenarios) * num_trials * 2
    _info(f"Run directory: logs/runs/{run_dir.name}")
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
        acp_trials: list[TrialRecord] = []

        for t in range(num_trials):
            _info(f"  Trial {t+1}/{num_trials} ...")
            try:
                ccs = CentralContractStore()
                sid = ccs.create_session(sname)
                noise = NoiseInjector(noise_rate=noise_rate, seed=42 + t)
                session = ACPSession(
                    session_id=sid,
                    ccs=ccs,
                    config=SessionConfig(
                        max_retries=acp_max_retries,
                        max_negotiation_rounds=acp_max_neg,
                    ),
                    noise_injector=noise,
                    verbose=False,
                )
                req  = RequestingAgent(backend=backend)
                resp = RespondingAgent(backend=backend)

                t0 = time.time()
                m  = session.run(req, resp, scenario)
                elapsed = time.time() - t0

                corruptions = noise._corruption_count
                noise_tag = f" [noise×{corruptions}]" if corruptions else " [no noise]"

                acp_steps.append(m.steps)
                acp_retries.append(m.retries)
                acp_errors.append(m.error_objects_issued)
                acp_tokens.append(m.tokens)
                acp_times.append(elapsed)
                acp_trials.append(TrialRecord(
                    trial=t + 1,
                    success=m.success,
                    corruptions=corruptions,
                    steps=m.steps,
                    retries=m.retries,
                    tokens=m.tokens,
                    seconds=elapsed,
                ))
                if m.success:
                    acp_successes += 1
                    _info(f"    COMMITTED  steps={m.steps} retries={m.retries} "
                          f"tokens={m.tokens} {elapsed:.1f}s{noise_tag}")
                else:
                    acp_failures.append(f"trial {t+1}: ABORTED{noise_tag}")
                    _info(f"    ABORTED    steps={m.steps} retries={m.retries} "
                          f"tokens={m.tokens} {elapsed:.1f}s{noise_tag}")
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
            trials=acp_trials,
            failures=acp_failures,
        ))

        # ── MCP trials ────────────────────────────────────────────────────────
        _section(f"MCP  |  {sname}")

        mcp_steps, mcp_retries, mcp_tokens, mcp_times = [], [], [], []
        mcp_successes = 0
        mcp_failures: list[str] = []
        mcp_trials: list[TrialRecord] = []

        for t in range(num_trials):
            _info(f"  Trial {t+1}/{num_trials} ...")
            try:
                noise = NoiseInjector(noise_rate=noise_rate, seed=42 + t)
                mcp = MCPSession(
                    max_retries=mcp_max_retries,
                    use_helper_agent=True,
                    noise_injector=noise,
                    backend=backend,
                    verbose=False,
                )
                t0 = time.time()
                r  = mcp.run(scenario)
                elapsed = time.time() - t0

                corruptions = noise._corruption_count
                noise_tag = f" [noise×{corruptions}]" if corruptions else " [no noise]"

                mcp_steps.append(r.steps)
                mcp_retries.append(r.retries)
                mcp_tokens.append(r.tokens)
                mcp_times.append(elapsed)
                mcp_trials.append(TrialRecord(
                    trial=t + 1,
                    success=r.success,
                    corruptions=corruptions,
                    steps=r.steps,
                    retries=r.retries,
                    tokens=r.tokens,
                    seconds=elapsed,
                ))
                if r.success:
                    mcp_successes += 1
                    _info(f"    SUCCESS  steps={r.steps} retries={r.retries} "
                          f"tokens={r.tokens} {elapsed:.1f}s{noise_tag}")
                else:
                    mcp_failures.append(f"trial {t+1}: FAILED{noise_tag}")
                    _info(f"    FAILED   steps={r.steps} retries={r.retries} "
                          f"tokens={r.tokens} {elapsed:.1f}s{noise_tag}")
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
            trials=mcp_trials,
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

        label_col = f"{r.scenario[:14]}/{r.protocol}"
        print("  " + row_fmt.format(
            label_col,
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
        m = mcp_by_s.get(sname)
        m_tcr = m.tcr if m else float("nan")
        direction = "ACP better" if a > m_tcr else ("MCP better" if m_tcr > a else "tied")
        _info(f"  {sname:<30} ACP={a:.2f}  MCP={m_tcr:.2f}  [{direction}]")

    # ── Save run artifacts ────────────────────────────────────────────────────
    _save_results(run_dir, results)
    _save_summary(run_dir, results, params)
    _update_index(run_dir, results, params)

    _info(f"\nRun saved to: logs/runs/{run_dir.name}/")
    _info(f"  params.json  — parameters used")
    _info(f"  results.json — raw aggregated data")
    _info(f"  summary.md   — formatted table")
    _info(f"Index updated: logs/index.md")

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
                         choices=[
                             "product_order_json", "user_profile_fetch", "data_transform",
                             "code_generation", "sql_generation", "api_composition", "form_filling",
                             "spider_concert_hall", "spider_student_advisor",
                             "humaneval_has_close_elements", "humaneval_sort_third",
                             "toolbench_weather_pipeline",
                         ],
                         default=["product_order_json"],
                         help="Scenarios to benchmark (default: product_order_json)")
    p_bench.add_argument("--label", default=None,
                         help="Short label for this run (e.g. 'prompt-fix', 'n10-noise02'). "
                              "Appended to the run directory name.")
    p_bench.add_argument("--acp-max-retries", dest="acp_max_retries", type=int, default=3,
                         help="ACP SessionConfig max_retries (default: 3)")
    p_bench.add_argument("--acp-max-neg-rounds", dest="acp_max_neg_rounds", type=int, default=3,
                         help="ACP SessionConfig max_negotiation_rounds (default: 3)")
    p_bench.add_argument("--mcp-max-retries", dest="mcp_max_retries", type=int, default=3,
                         help="MCP max_retries (default: 3)")

    # all
    p_all = sub.add_parser("all", help="unit + integration + benchmark")
    _add_backend_args(p_all)
    p_all.add_argument("--trials", type=int, default=3)
    p_all.add_argument("--noise",  type=float, default=0.2)
    p_all.add_argument("--scenarios", nargs="+",
                       choices=[
                           "product_order_json", "user_profile_fetch", "data_transform",
                           "code_generation", "sql_generation", "api_composition", "form_filling",
                           "spider_concert_hall", "spider_student_advisor",
                           "humaneval_has_close_elements", "humaneval_sort_third",
                           "toolbench_weather_pipeline",
                       ],
                       default=["product_order_json"])
    p_all.add_argument("--label", default=None)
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
