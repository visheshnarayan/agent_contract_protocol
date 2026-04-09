"""
acp/noise/injector.py

Fault injection layer for simulating hallucinations and tool-call errors.

From Section 5.1 of the paper:
  "Noise Layer: Randomly corrupt 15% of tool-call syntax
   (e.g., missing brackets, misspelled keys)."

The NoiseInjector wraps RespondingAgent output BEFORE the protocol sends it
to the RequestingAgent for verification.  This simulates the real-world
non-determinism of LLM outputs without modifying the actual LLM.

Noise types (NoiseType enum from primitives.py):
  MISSING_FIELD     — remove a required JSON field
  SYNTAX_ERROR      — corrupt JSON brackets / quotes to make it unparseable
  HALLUCINATED_TOOL — replace a known tool name with an invented one
  TRUNCATED_OUTPUT  — cut the response string mid-way
  WRONG_TYPE        — change a field value to the wrong type
"""

from __future__ import annotations

import json
import random
import re
from typing import Optional

from acp.primitives import NoiseType


class NoiseInjector:
    """
    Probabilistic fault injector.

    Usage:
        injector = NoiseInjector(noise_rate=0.15, seed=42)
        corrupted = injector.maybe_corrupt(raw_output, available_tools=["fetch_user"])
        was_corrupted = injector.last_was_corrupted
    """

    def __init__(
        self,
        noise_rate: float = 0.15,
        noise_types: Optional[list[NoiseType]] = None,
        seed: Optional[int] = None,
    ) -> None:
        """
        Args:
            noise_rate:   Probability [0.0, 1.0] that any given output is corrupted.
            noise_types:  Which corruption types to use.  Defaults to all types.
            seed:         RNG seed for reproducibility.
        """
        self.noise_rate = noise_rate
        self.noise_types = noise_types or list(NoiseType)
        self._rng = random.Random(seed)
        self.last_was_corrupted = False
        self.last_noise_type: Optional[NoiseType] = None
        self._corruption_count = 0
        self._total_attempts = 0

    def maybe_corrupt(
        self,
        raw_output: str,
        available_tools: Optional[list[str]] = None,
        required_fields: Optional[list[str]] = None,
    ) -> str:
        """
        Possibly corrupt `raw_output` based on noise_rate.

        Returns the original output if not corrupted, or a corrupted version.
        Sets `last_was_corrupted` and `last_noise_type` for inspection.
        """
        self._total_attempts += 1
        self.last_was_corrupted = False
        self.last_noise_type = None

        if self._rng.random() >= self.noise_rate:
            return raw_output

        noise_type = self._rng.choice(self.noise_types)
        corrupted = self._apply_noise(raw_output, noise_type, available_tools, required_fields)

        self.last_was_corrupted = True
        self.last_noise_type = noise_type
        self._corruption_count += 1
        return corrupted

    def _apply_noise(
        self,
        text: str,
        noise_type: NoiseType,
        available_tools: Optional[list[str]],
        required_fields: Optional[list[str]],
    ) -> str:
        """Dispatch to the appropriate corruption function."""
        if noise_type == NoiseType.MISSING_FIELD:
            return self._corrupt_missing_field(text, required_fields)
        elif noise_type == NoiseType.SYNTAX_ERROR:
            return self._corrupt_syntax(text)
        elif noise_type == NoiseType.HALLUCINATED_TOOL:
            return self._corrupt_hallucinate_tool(text, available_tools)
        elif noise_type == NoiseType.TRUNCATED_OUTPUT:
            return self._corrupt_truncate(text)
        elif noise_type == NoiseType.WRONG_TYPE:
            return self._corrupt_wrong_type(text)
        return text

    # ── Corruption Strategies ────────────────────────────────────────────────

    def _corrupt_missing_field(
        self,
        text: str,
        required_fields: Optional[list[str]],
    ) -> str:
        """Remove a required field from the JSON output."""
        try:
            data = json.loads(text.strip())
        except json.JSONDecodeError:
            # Already broken; just truncate further
            return self._corrupt_truncate(text)

        keys = required_fields or list(data.keys())
        if not keys:
            return text

        field_to_remove = self._rng.choice(keys)
        data.pop(field_to_remove, None)
        return json.dumps(data)

    def _corrupt_syntax(self, text: str) -> str:
        """Introduce a JSON syntax error (missing closing bracket, corrupt quote)."""
        strategy = self._rng.choice(["missing_brace", "corrupt_colon", "extra_comma"])

        if strategy == "missing_brace":
            # Remove a closing brace or bracket
            for char in reversed(text):
                if char in ('}', ']'):
                    idx = text.rfind(char)
                    return text[:idx] + text[idx + 1:]
            return text[:-1]  # fallback: remove last char

        elif strategy == "corrupt_colon":
            # Replace a : separator with something invalid
            match = re.search(r'"\s*:', text)
            if match:
                pos = match.start() + len(match.group()) - 1
                return text[:pos] + "=>" + text[pos + 1:]
            return text + "INVALID"

        else:  # extra_comma
            # Insert a trailing comma before closing brace (invalid JSON)
            match = re.search(r'\}(\s*)$', text)
            if match:
                pos = match.start()
                return text[:pos] + ",}" + text[pos + 1:]
            return text + ",}"

    def _corrupt_hallucinate_tool(
        self,
        text: str,
        available_tools: Optional[list[str]],
    ) -> str:
        """
        Replace a real tool name with a hallucinated one.

        Simulates the Appendix B scenario: get_usr_data instead of fetch_user_profile.
        """
        if not available_tools:
            return text

        hallucinated_names = [
            "get_usr_data", "fetch_user_info", "retrieve_profile",
            "getUserData", "pullUserRecord", "load_user",
            "get_record", "fetch_data_v2", "query_user",
        ]

        for tool in available_tools:
            if tool in text:
                replacement = self._rng.choice(hallucinated_names)
                return text.replace(tool, replacement, 1)

        # If no tool name found, inject a hallucinated tool call
        fake_tool = self._rng.choice(hallucinated_names)
        try:
            data = json.loads(text.strip())
            data["tool_call"] = f"{fake_tool}()"
            return json.dumps(data)
        except json.JSONDecodeError:
            return text + f'\n"tool": "{fake_tool}"'

    def _corrupt_truncate(self, text: str) -> str:
        """Cut the response string at a random mid-point."""
        if len(text) < 10:
            return text[:max(1, len(text) // 2)]
        # Cut between 30% and 70% through the string
        cut_point = self._rng.randint(len(text) // 3, 2 * len(text) // 3)
        return text[:cut_point]

    def _corrupt_wrong_type(self, text: str) -> str:
        """Change a field value to the wrong type."""
        try:
            data = json.loads(text.strip())
        except json.JSONDecodeError:
            return text

        if not data:
            return text

        key = self._rng.choice(list(data.keys()))
        original = data[key]

        if isinstance(original, str):
            data[key] = self._rng.randint(0, 999)         # str → int
        elif isinstance(original, (int, float)):
            data[key] = "INVALID_STRING"                   # number → str
        elif isinstance(original, bool):
            data[key] = "not_a_bool"                       # bool → str
        elif isinstance(original, list):
            data[key] = "should_be_list"                   # list → str
        elif isinstance(original, dict):
            data[key] = 42                                 # dict → int

        return json.dumps(data)

    # ── Statistics ───────────────────────────────────────────────────────────

    @property
    def corruption_rate(self) -> float:
        """Actual observed corruption rate across all calls."""
        if self._total_attempts == 0:
            return 0.0
        return self._corruption_count / self._total_attempts

    @property
    def stats(self) -> dict:
        return {
            "noise_rate": self.noise_rate,
            "total_attempts": self._total_attempts,
            "corruptions": self._corruption_count,
            "actual_rate": self.corruption_rate,
        }
