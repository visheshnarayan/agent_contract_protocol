"""
experiments/devlog.py

DevlogAgent — git automation + devlog writing for the ACP research loop.

Responsibilities:
  1. Commit sweep results (logs/sweeps/, logs/runs/, docs/figures/) after each iteration
  2. Create experiment branches for implementation changes suggested by ScientistAgent
  3. Append structured entries to devlog/DEV_LOG.md
  4. Tag significant milestone commits

Usage
-----
    from experiments.devlog import DevlogAgent

    agent = DevlogAgent()

    # After a sweep + analysis:
    agent.commit_sweep(sweep_id, analysis_path, figures_dir, message="Sweep v1: noise 0.0-0.5")

    # For an implementation change on a branch:
    branch = agent.create_experiment_branch("max-retries-5")
    # ... make changes ...
    agent.commit_impl_change(branch, "Increase max_retries to 5 for user_profile_fetch")

    # Append to devlog:
    agent.append_devlog_entry({
        "sweep_id":      "2026-04-10_120000_v1",
        "findings":      ["ACP TCR 0.87 vs MCP 0.13 at ε=0.2"],
        "next_action":   "Sweep max_retries=[2,3,5]",
    })
"""

from __future__ import annotations

import json
import subprocess
from datetime import datetime
from pathlib import Path
from typing import Optional

ROOT = Path(__file__).parent.parent
DEVLOG_PATH = ROOT / "devlog" / "DEV_LOG.md"


class DevlogAgent:
    """
    Handles all git operations and devlog updates for the research loop.

    All git operations run in ROOT (the repo root). If git is not available
    or the directory is not a git repo, operations degrade gracefully with
    warnings rather than crashing.
    """

    def __init__(self, dry_run: bool = False) -> None:
        """
        Parameters
        ----------
        dry_run : bool
            If True, print git commands but do not execute them.
        """
        self.dry_run = dry_run
        self._check_git()

    # ── Public API ────────────────────────────────────────────────────────────

    def commit_sweep(
        self,
        sweep_id: str,
        manifest_path: Path,
        analysis_path: Optional[Path] = None,
        figures_dir: Optional[Path] = None,
        message: Optional[str] = None,
    ) -> bool:
        """
        Stage and commit all artifacts from a completed sweep:
          - logs/sweeps/<sweep_id>/manifest.json
          - logs/sweeps/<sweep_id>/analysis.md (if present)
          - logs/sweeps/<sweep_id>/figures/ (if present)
          - logs/runs/ (any new run directories)
          - logs/index.md

        Returns True if a commit was made.
        """
        commit_msg = message or f"results: sweep {sweep_id}"

        paths_to_add = [
            str(manifest_path.relative_to(ROOT)),
        ]
        if analysis_path and analysis_path.exists():
            paths_to_add.append(str(analysis_path.relative_to(ROOT)))
        if figures_dir and figures_dir.exists():
            paths_to_add.append(str(figures_dir.relative_to(ROOT)))

        # Always include any new run data
        paths_to_add.append("logs/runs/")
        paths_to_add.append("logs/index.md")

        return self._git_add_and_commit(paths_to_add, commit_msg)

    def commit_graphs(
        self,
        sweep_id: str,
        figures_dir: Path,
        message: Optional[str] = None,
    ) -> bool:
        """Stage and commit generated figures for a sweep."""
        if not figures_dir.exists():
            print(f"[devlog] Warning: figures_dir does not exist: {figures_dir}")
            return False
        commit_msg = message or f"figures: graphs for sweep {sweep_id}"
        return self._git_add_and_commit(
            [str(figures_dir.relative_to(ROOT))], commit_msg
        )

    def create_experiment_branch(self, branch_name: str) -> str:
        """
        Create and check out a new experiment branch.
        Branch name is prefixed with 'experiment/' if not already.
        Returns the full branch name.
        """
        if not branch_name.startswith("experiment/"):
            branch_name = f"experiment/{branch_name}"

        self._git("checkout", "-b", branch_name)
        print(f"[devlog] Created branch: {branch_name}")
        return branch_name

    def commit_impl_change(
        self,
        branch_name: str,
        description: str,
        files: Optional[list[str]] = None,
    ) -> bool:
        """
        Commit an implementation change on the current branch.
        If files is None, stages all modified tracked files.
        """
        if files:
            return self._git_add_and_commit(files, description)
        else:
            return self._git_add_and_commit(["."], description)

    def merge_experiment_branch(self, branch_name: str, into: str = "main") -> bool:
        """
        Merge experiment branch back into base branch.
        Switches to base branch, merges, and deletes the experiment branch.
        """
        ok = self._git("checkout", into)
        if not ok:
            return False
        ok = self._git("merge", "--no-ff", branch_name, "-m",
                       f"merge: {branch_name} → {into}")
        if ok:
            self._git("branch", "-d", branch_name)
        return ok

    def append_devlog_entry(self, entry: dict) -> None:
        """
        Append a structured entry to devlog/DEV_LOG.md.

        Entry keys (all optional):
          sweep_id, iteration, findings, hypotheses,
          next_action, impl_changes, stop_condition
        """
        DEVLOG_PATH.parent.mkdir(parents=True, exist_ok=True)

        # Auto-number the entry
        entry_num = self._next_entry_number()
        date_str = datetime.now().strftime("%Y-%m-%d")
        sweep_id = entry.get("sweep_id", "unknown")
        iteration = entry.get("iteration", "")

        lines = [
            "",
            "---",
            "",
            f"## Entry {entry_num:03d} — {date_str}  Sweep iteration{' ' + str(iteration) if iteration else ''}",
            "",
            f"**Sweep ID:** `{sweep_id}`",
            "",
        ]

        findings = entry.get("findings", [])
        if findings:
            lines.append("### Key Findings")
            lines.append("")
            for f_ in findings:
                lines.append(f"- {f_}")
            lines.append("")

        hypotheses = entry.get("hypotheses", [])
        if hypotheses:
            lines.append("### Hypotheses")
            lines.append("")
            for h in hypotheses:
                lines.append(f"- {h}")
            lines.append("")

        impl_changes = entry.get("impl_changes", [])
        if impl_changes:
            lines.append("### Implementation Changes")
            lines.append("")
            for ch in impl_changes:
                desc = ch.get("description", str(ch))
                file_ = ch.get("file", "")
                type_ = ch.get("type", "")
                tag = f"  `[{type_}]`" if type_ else ""
                file_tag = f"  — `{file_}`" if file_ else ""
                lines.append(f"- {desc}{file_tag}{tag}")
            lines.append("")

        next_action = entry.get("next_action", "")
        if next_action:
            lines.append("### Next Action")
            lines.append("")
            lines.append(next_action)
            lines.append("")

        stop = entry.get("stop_condition", "")
        if stop:
            lines.append(f"**Stop condition:** `{stop}`")
            lines.append("")

        # Figures reference
        figures_dir = entry.get("figures_dir")
        if figures_dir:
            lines.append("### Generated Figures")
            lines.append("")
            fig_path = Path(figures_dir)
            if fig_path.exists():
                for fig in sorted(fig_path.glob("*.png")):
                    rel = fig.relative_to(ROOT)
                    lines.append(f"- [{fig.name}]({rel})")
            lines.append("")

        with open(DEVLOG_PATH, "a") as f:
            f.write("\n".join(lines) + "\n")

        print(f"[devlog] Appended entry {entry_num:03d} to {DEVLOG_PATH.relative_to(ROOT)}")

        # Commit the devlog update
        self._git_add_and_commit(
            [str(DEVLOG_PATH.relative_to(ROOT))],
            f"devlog: entry {entry_num:03d} — {sweep_id}",
        )

    def tag_milestone(self, tag_name: str, message: str) -> bool:
        """Create an annotated git tag for a significant result."""
        return self._git("tag", "-a", tag_name, "-m", message)

    def current_branch(self) -> str:
        result = subprocess.run(
            ["git", "rev-parse", "--abbrev-ref", "HEAD"],
            cwd=ROOT, capture_output=True, text=True,
        )
        return result.stdout.strip() if result.returncode == 0 else "unknown"

    # ── Internals ─────────────────────────────────────────────────────────────

    def _check_git(self) -> None:
        result = subprocess.run(
            ["git", "rev-parse", "--git-dir"],
            cwd=ROOT, capture_output=True,
        )
        if result.returncode != 0:
            print("[devlog] Warning: not a git repository — git operations will be skipped")
            self._has_git = False
        else:
            self._has_git = True

    def _git(self, *args: str) -> bool:
        """Run a git command. Returns True on success."""
        if not self._has_git:
            return False
        cmd = ["git"] + list(args)
        if self.dry_run:
            print(f"[devlog/dry-run] {' '.join(cmd)}")
            return True
        result = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"[devlog] git {' '.join(args)} failed: {result.stderr.strip()}")
            return False
        return True

    def _git_add_and_commit(self, paths: list[str], message: str) -> bool:
        """Stage paths and create a commit. Returns True if commit was made."""
        if not self._has_git:
            return False

        # Check if there's anything to stage
        for path in paths:
            self._git("add", path)

        # Check if there are staged changes
        result = subprocess.run(
            ["git", "diff", "--cached", "--quiet"],
            cwd=ROOT, capture_output=True,
        )
        if result.returncode == 0:
            # Nothing staged
            print(f"[devlog] Nothing to commit for: {message}")
            return False

        full_message = f"{message}\n\nCo-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>"

        if self.dry_run:
            print(f"[devlog/dry-run] git commit -m {message!r}")
            return True

        result = subprocess.run(
            ["git", "commit", "-m", full_message],
            cwd=ROOT, capture_output=True, text=True,
        )
        if result.returncode == 0:
            # Extract short SHA from commit output
            sha_line = [l for l in result.stdout.split("\n") if l.startswith("[")]
            sha_info = sha_line[0] if sha_line else ""
            print(f"[devlog] Committed: {message!r}  {sha_info}")
            return True
        else:
            print(f"[devlog] Commit failed: {result.stderr.strip()}")
            return False

    def _next_entry_number(self) -> int:
        """Read DEV_LOG.md to find the next entry number."""
        if not DEVLOG_PATH.exists():
            return 1
        import re
        with open(DEVLOG_PATH) as f:
            content = f.read()
        matches = re.findall(r"^## Entry (\d+)", content, re.MULTILINE)
        if not matches:
            return 1
        return max(int(m) for m in matches) + 1
