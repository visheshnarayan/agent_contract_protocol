"""
experiments/scientist.py

ScientistAgent — a Claude-backed AI/ML research agent that:
  1. Reads a completed sweep's results
  2. Analyzes TCR, token efficiency, retry patterns, and recovery rates
  3. Proposes the next parameter set to run
  4. Writes a structured analysis + hypothesis to analysis.md

The agent acts as an ICML reviewer / ML scientist — it looks for:
  - The noise breakpoint where ACP's advantage becomes dominant
  - Diminishing returns on max_retries
  - Whether TCR improvements are real or noise variance
  - Concrete parameter changes that would strengthen the paper's claims

Usage
-----
    from experiments.scientist import ScientistAgent

    agent = ScientistAgent()
    recommendation = agent.analyze(manifest_path="logs/sweeps/.../manifest.json")
    print(recommendation.next_sweep_config)
    print(recommendation.analysis_path)

Output
------
    logs/sweeps/<sweep_id>/analysis.md     — narrative writeup
    Recommendation object with next SweepConfig
"""

from __future__ import annotations

import json
import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

import anthropic

ROOT = Path(__file__).parent.parent


@dataclass
class ScientistRecommendation:
    """The structured output from one ScientistAgent analysis pass."""
    sweep_id:         str
    analysis_path:    Path
    key_findings:     list[str]
    hypotheses:       list[str]
    next_noise_rates: list[float]
    next_max_retries: list[int]
    next_max_neg_rounds: list[int]
    next_trials:      int
    impl_suggestions: list[dict]   # [{description, file, type}]
    stop_condition:   str          # "continue" | "sufficient_data" | "diminishing_returns"
    confidence:       str          # "high" | "medium" | "low"
    raw_response:     str = ""


class ScientistAgent:
    """
    Claude-backed ML scientist for ACP parameter analysis.

    Reads sweep results and produces the next experiment recommendation.
    Uses claude-sonnet-4-6 at temperature=0.3 for analytical consistency.
    """

    MODEL = "claude-sonnet-4-6"   # scientist always gets Sonnet — analysis quality matters
    TEMPERATURE = 0.3

    SYSTEM_PROMPT = """\
You are an ML scientist reviewing results from an experiment comparing two \
multi-agent communication protocols: ACP (stateful, session-based) and MCP (stateless, fire-and-forget).

The experiment sweeps noise injection rate (ε) and protocol parameters to characterize:
  - Resilience: how TCR (Task Completion Rate) degrades with noise
  - Efficiency: token cost under different noise conditions
  - Recovery: how well ACP's structured error correction works

Your job is to:
1. Identify the key statistical patterns in the results
2. Form concrete hypotheses about what parameters drive the outcomes
3. Recommend the MOST INFORMATIVE next set of experiments
4. Flag any anomalies or methodological concerns

Prioritize SPECIFICITY over generality. Name exact metrics, scenarios, and parameter values.
The goal is to produce publication-quality evidence for an ICML position paper."""

    def __init__(
        self,
        api_key: Optional[str] = None,
        backend: str = "anthropic",
        base_url: Optional[str] = None,
        model: Optional[str] = None,
    ) -> None:
        """
        Parameters
        ----------
        api_key  : Anthropic API key (reads ANTHROPIC_API_KEY if not provided)
        backend  : "anthropic" (default) or "openai_compatible" for local models
        base_url : Base URL for openai_compatible backends (e.g. LM Studio)
        model    : Model override (defaults to claude-sonnet-4-6 for anthropic)
        """
        self.backend = backend
        if backend == "anthropic":
            key = api_key or os.environ.get("ANTHROPIC_API_KEY")
            if not key:
                raise ValueError(
                    "ANTHROPIC_API_KEY not set. "
                    "Pass api_key= or use --backend openai_compatible for local models."
                )
            self.client = anthropic.Anthropic(api_key=key)
            if model:
                self.MODEL = model
        else:
            # OpenAI-compatible local backend (LM Studio, Ollama, etc.)
            from openai import OpenAI
            self.oai_client = OpenAI(
                base_url=base_url or "http://localhost:1234/v1",
                api_key="local",
            )
            self.MODEL = model or "local-model"
            self.client = None  # not used for openai_compatible

    def analyze(self, manifest_path: str | Path) -> ScientistRecommendation:
        """
        Run the full analysis pipeline for a completed sweep.

        Returns a ScientistRecommendation with the next sweep config
        and an analysis.md written to the sweep directory.
        """
        manifest_path = Path(manifest_path)
        sweep_dir = manifest_path.parent

        # Load manifest + all results
        with open(manifest_path) as f:
            manifest = json.load(f)
        sweep_id = manifest.get("sweep_id", sweep_dir.name)

        results_summary = self._build_results_summary(manifest_path)
        prompt = self._build_prompt(sweep_id, manifest, results_summary)

        print(f"\n[scientist] Analyzing sweep: {sweep_id}")
        print(f"  Backend: {self.backend}  Model: {self.MODEL}  temperature={self.TEMPERATURE}")
        print("  Calling LLM API...")

        if self.backend == "anthropic":
            response = self.client.messages.create(
                model=self.MODEL,
                max_tokens=4096,
                temperature=self.TEMPERATURE,
                system=self.SYSTEM_PROMPT,
                messages=[{"role": "user", "content": prompt}],
            )
            raw = response.content[0].text
        else:
            # OpenAI-compatible (LM Studio, Ollama, etc.)
            response = self.oai_client.chat.completions.create(
                model=self.MODEL,
                max_tokens=4096,
                temperature=self.TEMPERATURE,
                messages=[
                    {"role": "system", "content": self.SYSTEM_PROMPT},
                    {"role": "user",   "content": prompt},
                ],
            )
            raw = response.choices[0].message.content

        # Parse the structured JSON section from the response
        rec_dict = self._parse_recommendation(raw)

        # Write analysis.md
        analysis_path = sweep_dir / "analysis.md"
        self._write_analysis(analysis_path, sweep_id, raw, rec_dict)
        print(f"  Analysis written: {analysis_path.relative_to(ROOT)}")

        # Hard caps — prevent runaway sweeps from burning API credits
        MAX_NOISE_RATES  = 6
        MAX_RETRY_VALUES = 4
        MAX_RETRIES_CAP  = 5
        MAX_TRIALS       = 5

        raw_noise   = rec_dict.get("next_noise_rates", [0.0, 0.1, 0.2, 0.3, 0.5])
        raw_retries = rec_dict.get("next_max_retries", [3])
        raw_trials  = rec_dict.get("next_trials", 3)

        capped_noise   = sorted(set(raw_noise))[:MAX_NOISE_RATES]
        capped_retries = [min(r, MAX_RETRIES_CAP) for r in sorted(set(raw_retries))[:MAX_RETRY_VALUES]]
        capped_trials  = min(int(raw_trials), MAX_TRIALS)

        if capped_noise != raw_noise or capped_retries != raw_retries or capped_trials != raw_trials:
            print(f"  [scientist] Recommendations capped:")
            print(f"    noise_rates: {raw_noise} → {capped_noise}")
            print(f"    max_retries: {raw_retries} → {capped_retries}")
            print(f"    trials:      {raw_trials} → {capped_trials}")

        rec = ScientistRecommendation(
            sweep_id=sweep_id,
            analysis_path=analysis_path,
            key_findings=rec_dict.get("key_findings", []),
            hypotheses=rec_dict.get("hypotheses", []),
            next_noise_rates=capped_noise,
            next_max_retries=capped_retries,
            next_max_neg_rounds=rec_dict.get("next_max_neg_rounds", [3]),
            next_trials=capped_trials,
            impl_suggestions=rec_dict.get("impl_suggestions", []),
            stop_condition=rec_dict.get("stop_condition", "continue"),
            confidence=rec_dict.get("confidence", "medium"),
            raw_response=raw,
        )

        print(f"  Stop condition: {rec.stop_condition}")
        print(f"  Confidence: {rec.confidence}")
        if rec.key_findings:
            print(f"  Key findings:")
            for f_ in rec.key_findings:
                print(f"    - {f_}")

        return rec

    # ── Prompt construction ───────────────────────────────────────────────────

    def _build_results_summary(self, manifest_path: Path) -> str:
        """Build a concise text summary of all results from the sweep."""
        from experiments.graphs import load_sweep_data
        data = load_sweep_data(manifest_path)
        records = data["records"]

        if not records:
            return "No results available yet."

        lines = []
        noise_rates = sorted({r["noise_rate"] for r in records})
        max_retries_vals = sorted({r["max_retries"] for r in records})
        scenarios = sorted({r["scenario"] for r in records})

        lines.append(f"Noise rates tested: {noise_rates}")
        lines.append(f"max_retries tested: {max_retries_vals}")
        lines.append(f"Scenarios: {scenarios}")
        lines.append("")

        for mr in max_retries_vals:
            lines.append(f"=== max_retries = {mr} ===")
            for scenario in scenarios:
                lines.append(f"\n  Scenario: {scenario}")
                lines.append(f"  {'ε':<6} {'Protocol':<8} {'TCR':<6} {'Steps':<7} {'Retries':<9} {'Tokens':<8} {'Sec':<6}")
                lines.append(f"  {'-'*55}")
                for ε in noise_rates:
                    for proto in ["ACP", "MCP"]:
                        recs = [r for r in records
                                if r["noise_rate"] == ε
                                and r["protocol"] == proto
                                and r["scenario"] == scenario
                                and r["max_retries"] == mr]
                        if recs:
                            r = recs[0]
                            lines.append(
                                f"  {ε:<6.2f} {proto:<8} {r['tcr']:<6.2f} "
                                f"{r['avg_steps']:<7.1f} {r['avg_retries']:<9.1f} "
                                f"{r['avg_tokens']:<8.0f} {r['avg_seconds']:<6.1f}"
                            )
            lines.append("")

        # Compute ACP vs MCP mean TCR delta per noise rate
        lines.append("=== ACP vs MCP Mean TCR Delta ===")
        for ε in noise_rates:
            acp_tcrs = [r["tcr"] for r in records if r["noise_rate"] == ε and r["protocol"] == "ACP"]
            mcp_tcrs = [r["tcr"] for r in records if r["noise_rate"] == ε and r["protocol"] == "MCP"]
            if acp_tcrs and mcp_tcrs:
                mean_acp = sum(acp_tcrs) / len(acp_tcrs)
                mean_mcp = sum(mcp_tcrs) / len(mcp_tcrs)
                lines.append(f"  ε={ε:.2f}: ACP={mean_acp:.2f}  MCP={mean_mcp:.2f}  Δ={mean_acp - mean_mcp:+.2f}")

        return "\n".join(lines)

    def _build_prompt(self, sweep_id: str, manifest: dict, results_summary: str) -> str:
        config = manifest.get("config", {})
        n_runs = len(manifest.get("runs", []))
        n_ok = sum(1 for r in manifest.get("runs", []) if r.get("status") == "ok")

        return f"""\
## Sweep: {sweep_id}

### Sweep Configuration
- Noise rates: {config.get("noise_rates")}
- max_retries options: {config.get("max_retries_options")}
- max_neg_rounds options: {config.get("max_neg_rounds_options")}
- Trials per cell: {config.get("trials")}
- Scenarios: {config.get("scenarios")}
- Backend: {config.get("backend")}
- Total cells: {n_runs} ({n_ok} completed successfully)

### Results

{results_summary}

---

## Your Task

Analyze these results and provide:

1. **Key Findings** — the 3-5 most important statistical observations. Be specific about \
which scenarios, noise rates, and protocols show the most interesting patterns.

2. **Hypotheses** — what mechanistic explanations account for these patterns? \
Specifically: where does ACP's error recovery provide meaningful benefit vs overhead?

3. **Next Experiment Recommendation** — what parameter combination should we run next \
to best strengthen the paper's claims? Consider:
   - Is the noise sweep dense enough to establish the resilience curve shape?
   - Are there max_retries values that would reveal diminishing returns?
   - Any scenarios that need more trials to reduce variance?

4. **Implementation Suggestions** — are there any changes to the ACP implementation \
(parameters, prompts, logic) that the results suggest would improve performance? \
List each as a specific, actionable change.

5. **Stop Condition** — should we run more experiments ("continue"), or is the data \
sufficient for the paper ("sufficient_data"), or are further experiments unlikely to \
add value ("diminishing_returns")?

**Budget constraint:** Keep next_trials ≤ 5, max_retries values ≤ 5 (at most 4 values), \
noise_rates ≤ 6 values. We have limited API credits so prioritize the highest-signal experiments.

---

Provide your response in two parts:

**Part 1: Narrative Analysis** (markdown prose)

**Part 2: Structured Recommendation** (must be valid JSON in a ```json block)
```json
{{
  "key_findings": ["...", "..."],
  "hypotheses": ["...", "..."],
  "next_noise_rates": [0.0, 0.1, ...],
  "next_max_retries": [3],
  "next_max_neg_rounds": [3],
  "next_trials": 5,
  "impl_suggestions": [
    {{
      "description": "...",
      "file": "acp/agents/requesting.py",
      "type": "prompt_change | parameter_change | logic_change"
    }}
  ],
  "stop_condition": "continue | sufficient_data | diminishing_returns",
  "confidence": "high | medium | low"
}}
```
"""

    # ── Response parsing ──────────────────────────────────────────────────────

    def _parse_recommendation(self, raw: str) -> dict:
        """Extract the JSON recommendation block from the response."""
        import re
        pattern = r"```json\s*(.*?)\s*```"
        matches = re.findall(pattern, raw, re.DOTALL)
        if not matches:
            # Fallback: return safe defaults
            return {
                "key_findings": ["Could not parse structured response."],
                "hypotheses": [],
                "next_noise_rates": [0.0, 0.1, 0.2, 0.3, 0.5],
                "next_max_retries": [3],
                "next_max_neg_rounds": [3],
                "next_trials": 5,
                "impl_suggestions": [],
                "stop_condition": "continue",
                "confidence": "low",
            }
        try:
            return json.loads(matches[-1])
        except json.JSONDecodeError:
            return {
                "key_findings": ["JSON parse error in structured response."],
                "hypotheses": [],
                "next_noise_rates": [0.0, 0.1, 0.2, 0.3, 0.5],
                "next_max_retries": [3],
                "next_max_neg_rounds": [3],
                "next_trials": 5,
                "impl_suggestions": [],
                "stop_condition": "continue",
                "confidence": "low",
            }

    def _write_analysis(
        self,
        path: Path,
        sweep_id: str,
        raw_response: str,
        rec: dict,
    ) -> None:
        """Write the full analysis markdown to path."""
        from datetime import datetime
        lines = [
            f"# Scientist Analysis — {sweep_id}",
            "",
            f"> Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}  |  "
            f"Model: {self.MODEL}  |  Stop condition: {rec.get('stop_condition', '?')}  |  "
            f"Confidence: {rec.get('confidence', '?')}",
            "",
            "---",
            "",
            raw_response,
        ]
        with open(path, "w") as f:
            f.write("\n".join(lines) + "\n")
