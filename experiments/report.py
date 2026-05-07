"""
experiments/report.py

Report generation — produces Table 1 from the paper.

Table format (from Section 5.5):
  Noise (ε) | Protocol | TCR↑ | Avg. Steps | Avg. Retries | Err. Objects | Tokens
"""

from __future__ import annotations

from experiments.runner import AggregateResult


def print_comparison_table(results: list[AggregateResult], scenario: str = "") -> None:
    """
    Print a comparison table mirroring Table 1 of the paper.

    Groups results by scenario, then by noise_rate, showing ACP and MCP side-by-side.
    """
    # Filter by scenario if specified
    if scenario:
        results = [r for r in results if r.scenario == scenario]

    if not results:
        print("No results to display.")
        return

    scenarios = sorted({r.scenario for r in results})

    for scen in scenarios:
        scen_results = [r for r in results if r.scenario == scen]
        noise_rates = sorted({r.noise_rate for r in scen_results})

        print(f"\n{'─'*80}")
        print(f"  Scenario: {scen}")
        print(f"{'─'*80}")

        header = (
            f"{'Noise (ε)':<12} {'Protocol':<8} {'TCR↑':<8} "
            f"{'Avg Steps':<12} {'Avg Retries':<13} {'Err Objects':<13} {'Tokens':<10}"
        )
        print(header)
        print("─" * 80)

        for noise_rate in noise_rates:
            rate_results = [r for r in scen_results if r.noise_rate == noise_rate]
            # ACP first, then MCP
            for protocol in ["ACP", "MCP"]:
                r = next((x for x in rate_results if x.protocol == protocol), None)
                if r is None:
                    continue

                noise_label = f"{noise_rate:.1f}" if noise_rate == noise_rates[0] or True else ""
                tcr_str = f"{r.tcr:.2f}"

                print(
                    f"{noise_label:<12} {r.protocol:<8} {tcr_str:<8} "
                    f"{r.avg_steps:<12.1f} {r.avg_retries:<13.1f} "
                    f"{r.avg_error_objects:<13.1f} {r.avg_tokens:<10.0f}"
                )
            print()

        print("─" * 80)


def print_summary(results: list[AggregateResult]) -> None:
    """Print a high-level summary of all results."""
    print("\n" + "=" * 80)
    print("  EXPERIMENT SUMMARY")
    print("=" * 80)

    acp_results = [r for r in results if r.protocol == "ACP"]
    mcp_results = [r for r in results if r.protocol == "MCP"]

    if acp_results:
        avg_acp_tcr = sum(r.tcr for r in acp_results) / len(acp_results)
        print(f"\n  ACP  — Mean TCR: {avg_acp_tcr:.2f}  (across all scenarios/noise levels)")

    if mcp_results:
        avg_mcp_tcr = sum(r.tcr for r in mcp_results) / len(mcp_results)
        print(f"  MCP  — Mean TCR: {avg_mcp_tcr:.2f}")

    if acp_results and mcp_results:
        improvement = avg_acp_tcr - avg_mcp_tcr
        print(f"\n  ACP Reliability Dividend: +{improvement:.2f} TCR over MCP")
        print(
            "\n  Note: ACP incurs higher token and step overhead as a necessary premium\n"
            "  for execution certainty and session-level atomicity (Section 5.7)."
        )

    print("=" * 80)


def export_csv(results: list[AggregateResult], path: str = "results.csv") -> None:
    """Export results to CSV for further analysis."""
    import csv

    fields = [
        "scenario", "protocol", "noise_rate", "num_trials",
        "tcr", "avg_steps", "avg_retries", "avg_error_objects",
        "avg_tokens", "avg_revisions", "avg_duration",
    ]

    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for r in results:
            writer.writerow({
                "scenario": r.scenario,
                "protocol": r.protocol,
                "noise_rate": r.noise_rate,
                "num_trials": r.num_trials,
                "tcr": round(r.tcr, 3),
                "avg_steps": round(r.avg_steps, 1),
                "avg_retries": round(r.avg_retries, 1),
                "avg_error_objects": round(r.avg_error_objects, 1),
                "avg_tokens": round(r.avg_tokens, 0),
                "avg_revisions": round(r.avg_revisions, 1),
                "avg_duration": round(r.avg_duration, 2),
            })
    print(f"\nResults exported to: {path}")
