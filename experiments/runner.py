"""
experiments/runner.py

ExperimentRunner — orchestrates ACP vs. MCP comparison trials.

Implements the evaluation methodology from Section 5 of the paper:
  - Noise injection at configurable rates (ε = 0.0, 0.1, 0.2)
  - Multiple trials per (scenario, protocol, noise_rate) combination
  - Tracks metrics: TCR, avg_steps, avg_retries, err_objects, tokens

Maps to Table 1 of the paper:
  Noise (ε) | Protocol | TCR↑ | Avg. Steps | Avg. Retries | Err. Objects | Tokens
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Optional

from acp.agents.requesting import RequestingAgent
from acp.agents.responding import RespondingAgent
from acp.backend import BackendConfig
from acp.ccs import CentralContractStore
from acp.noise.injector import NoiseInjector
from acp.primitives import NoiseType, SessionMetrics
from acp.session import ACPSession, SessionConfig
from baseline.mcp_session import MCPSession

if TYPE_CHECKING:
    from acp.logger import RunLogger


@dataclass
class TrialResult:
    """Result of a single protocol trial."""
    protocol: str          # "ACP" or "MCP"
    scenario: str
    noise_rate: float
    trial_num: int
    success: bool
    steps: int
    retries: int
    error_objects: int
    tokens: int
    contract_revisions: int
    duration_seconds: float


@dataclass
class AggregateResult:
    """Aggregated results across N trials for a (protocol, scenario, noise_rate) combination."""
    protocol: str
    scenario: str
    noise_rate: float
    num_trials: int
    tcr: float              # Task Completion Rate
    avg_steps: float
    avg_retries: float
    avg_error_objects: float
    avg_tokens: float
    avg_revisions: float
    avg_duration: float
    trials: list[TrialResult] = field(default_factory=list)


class ExperimentRunner:
    """
    Runs paired ACP vs. MCP experiments across scenarios and noise levels.

    Usage:
        runner = ExperimentRunner(num_trials=5)
        results = runner.run_comparison(
            scenarios=[PRODUCT_ORDER_TASK, USER_PROFILE_TASK],
            noise_rates=[0.0, 0.1, 0.2],
        )
        runner.print_table(results)
    """

    def __init__(
        self,
        num_trials: int = 5,
        max_retries: int = 3,
        verbose: bool = True,
        seed: Optional[int] = 42,
        backend: Optional[BackendConfig] = None,
        logger: Optional["RunLogger"] = None,
    ) -> None:
        self.num_trials = num_trials
        self.max_retries = max_retries
        self.verbose = verbose
        self.seed = seed
        self.backend = backend or BackendConfig.anthropic()
        self.logger = logger

    def run_comparison(
        self,
        scenarios: list[dict],
        noise_rates: list[float],
    ) -> list[AggregateResult]:
        """
        Run ACP and MCP across all (scenario, noise_rate) combinations.

        Returns a list of AggregateResult, one per (protocol, scenario, noise_rate).
        """
        all_results: list[AggregateResult] = []

        for scenario in scenarios:
            for noise_rate in noise_rates:
                print(f"\n{'='*70}")
                print(f"SCENARIO: {scenario['name']}  |  noise_rate: {noise_rate}")
                print(f"{'='*70}")

                # Run ACP trials
                acp_trials = self._run_acp_trials(scenario, noise_rate)
                all_results.append(self._aggregate("ACP", scenario["name"], noise_rate, acp_trials))

                # Run MCP trials
                mcp_trials = self._run_mcp_trials(scenario, noise_rate)
                all_results.append(self._aggregate("MCP", scenario["name"], noise_rate, mcp_trials))

        return all_results

    # ── ACP Trials ───────────────────────────────────────────────────────────

    def _run_acp_trials(self, scenario: dict, noise_rate: float) -> list[TrialResult]:
        """Run N ACP trials for a given scenario and noise rate."""
        trials = []
        for trial in range(self.num_trials):
            print(f"\n  [ACP] Trial {trial + 1}/{self.num_trials}")

            # Fresh agents and CCS per trial (simulates independent sessions)
            requesting_agent = RequestingAgent(backend=self.backend, logger=self.logger)
            responding_agent = RespondingAgent(backend=self.backend, logger=self.logger)
            ccs = CentralContractStore()

            noise_injector = NoiseInjector(
                noise_rate=noise_rate,
                seed=self.seed + trial if self.seed is not None else None,
            )

            session_id = ccs.create_session(scenario["name"])
            session = ACPSession(
                session_id=session_id,
                ccs=ccs,
                config=SessionConfig(max_retries=self.max_retries),
                noise_injector=noise_injector,
                verbose=self.verbose,
                logger=self.logger,
            )

            metrics: SessionMetrics = session.run(
                requesting_agent=requesting_agent,
                responding_agent=responding_agent,
                task_spec=scenario,
            )

            trials.append(TrialResult(
                protocol="ACP",
                scenario=scenario["name"],
                noise_rate=noise_rate,
                trial_num=trial + 1,
                success=metrics.success,
                steps=metrics.steps,
                retries=metrics.retries,
                error_objects=metrics.error_objects_issued,
                tokens=metrics.tokens,
                contract_revisions=metrics.contract_revisions,
                duration_seconds=metrics.duration_seconds,
            ))

        return trials

    # ── MCP Trials ───────────────────────────────────────────────────────────

    def _run_mcp_trials(self, scenario: dict, noise_rate: float) -> list[TrialResult]:
        """Run N MCP trials for a given scenario and noise rate."""
        trials = []
        for trial in range(self.num_trials):
            print(f"\n  [MCP] Trial {trial + 1}/{self.num_trials}")

            noise_injector = NoiseInjector(
                noise_rate=noise_rate,
                seed=self.seed + trial if self.seed is not None else None,
            )

            mcp = MCPSession(
                max_retries=self.max_retries,
                use_helper_agent=True,
                noise_injector=noise_injector,
                backend=self.backend,
                verbose=self.verbose,
                logger=self.logger,
            )

            result = mcp.run(scenario)
            sm = result.to_session_metrics()

            trials.append(TrialResult(
                protocol="MCP",
                scenario=scenario["name"],
                noise_rate=noise_rate,
                trial_num=trial + 1,
                success=result.success,
                steps=result.steps,
                retries=result.retries,
                error_objects=0,
                tokens=result.tokens,
                contract_revisions=0,
                duration_seconds=sm.duration_seconds,
            ))

        return trials

    # ── Aggregation ──────────────────────────────────────────────────────────

    def _aggregate(
        self,
        protocol: str,
        scenario: str,
        noise_rate: float,
        trials: list[TrialResult],
    ) -> AggregateResult:
        if not trials:
            return AggregateResult(
                protocol=protocol, scenario=scenario, noise_rate=noise_rate,
                num_trials=0, tcr=0.0, avg_steps=0.0, avg_retries=0.0,
                avg_error_objects=0.0, avg_tokens=0.0, avg_revisions=0.0,
                avg_duration=0.0,
            )

        n = len(trials)
        return AggregateResult(
            protocol=protocol,
            scenario=scenario,
            noise_rate=noise_rate,
            num_trials=n,
            tcr=sum(1 for t in trials if t.success) / n,
            avg_steps=sum(t.steps for t in trials) / n,
            avg_retries=sum(t.retries for t in trials) / n,
            avg_error_objects=sum(t.error_objects for t in trials) / n,
            avg_tokens=sum(t.tokens for t in trials) / n,
            avg_revisions=sum(t.contract_revisions for t in trials) / n,
            avg_duration=sum(t.duration_seconds for t in trials) / n,
            trials=trials,
        )
