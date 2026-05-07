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
  MISSING_FIELD        — remove a required JSON field
  SYNTAX_ERROR         — corrupt JSON brackets / quotes to make it unparseable
  HALLUCINATED_TOOL    — replace a known tool name with an invented one
  TRUNCATED_OUTPUT     — cut the response string mid-way
  WRONG_TYPE           — change a field value to the wrong type
  SEMANTIC_CORRUPTION  — plausible-but-wrong field content; structurally valid
                         JSON so MCP _is_valid() passes, but the oracle fails.
                         This is the primary noise type for exposing MCP FPs.
                         Domain-specific mutations:
                           code  → subtle off-by-one / loop-boundary bug
                           SQL   → flip comparison operator or remove condition
                           tools → flip is_safe boolean / swap tool order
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
        per_session: bool = False,
        wrong_output_template: Optional[str] = None,
    ) -> None:
        """
        Args:
            noise_rate:   Probability [0.0, 1.0] that any given output is corrupted.
            noise_types:  Which corruption types to use.  Defaults to all types.
            seed:         RNG seed for reproducibility.
            per_session:  If True, noise fires at most once per session instance.
                          After the first corruption, all subsequent calls return the
                          raw output unchanged.  This makes the noise model
                          per-session rather than per-call, giving ACP and MCP the
                          same number of corruption events regardless of how many
                          LLM calls each protocol makes.  Use this for the primary
                          comparison (recovery quality); use per_session=False for
                          stress-testing protocol resilience under sustained noise.
            wrong_output_template: Pre-fabricated JSON string to return when
                          SEMANTIC_CORRUPTION fires.  Bypasses regex-based mutation
                          entirely — guaranteed to fail the execution oracle regardless
                          of what the LLM generated.  Set per-scenario in
                          dataset_scenarios.py under "noise_wrong_output".
        """
        self.noise_rate = noise_rate
        self.noise_types = noise_types or list(NoiseType)
        self._rng = random.Random(seed)
        self.per_session = per_session
        self.wrong_output_template = wrong_output_template
        self.last_was_corrupted = False
        self.last_noise_type: Optional[NoiseType] = None
        self._corruption_count = 0
        self._total_attempts = 0

    def maybe_corrupt(
        self,
        raw_output: str,
        available_tools: Optional[list[str]] = None,
        required_fields: Optional[list[str]] = None,
        sensitive_fields: Optional[list[str]] = None,
    ) -> str:
        """
        Possibly corrupt `raw_output` based on noise_rate.

        Returns the original output if not corrupted, or a corrupted version.
        Sets `last_was_corrupted` and `last_noise_type` for inspection.

        Args:
            sensitive_fields: Fields containing semantically critical content
                (e.g. 'implementation', 'query', 'is_safe').  Used by
                SEMANTIC_CORRUPTION to pick where to inject the plausible-but-wrong
                mutation.  Falls back to all fields if not provided.
        """
        self._total_attempts += 1
        self.last_was_corrupted = False
        self.last_noise_type = None

        # Per-session cap: once noise has fired once this session, pass through cleanly.
        if self.per_session and self._corruption_count >= 1:
            return raw_output

        if self._rng.random() >= self.noise_rate:
            return raw_output

        noise_type = self._rng.choice(self.noise_types)

        if (noise_type == NoiseType.SEMANTIC_CORRUPTION
                and self.wrong_output_template is not None):
            self.last_was_corrupted = True
            self.last_noise_type = noise_type
            self._corruption_count += 1
            return self.wrong_output_template

        corrupted = self._apply_noise(raw_output, noise_type, available_tools,
                                      required_fields, sensitive_fields)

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
        sensitive_fields: Optional[list[str]] = None,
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
        elif noise_type == NoiseType.SEMANTIC_CORRUPTION:
            return self._corrupt_semantic(text, sensitive_fields)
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

    def _corrupt_semantic(
        self,
        text: str,
        sensitive_fields: Optional[list[str]],
    ) -> str:
        """
        Inject a plausible-but-wrong mutation into a semantically critical field.

        The output remains structurally valid JSON with all required fields present,
        so MCP's _is_valid() (field-presence check) passes and MCP commits the wrong
        answer → FP.  ACP's execution-based oracle (unit tests / SQL execution) catches
        the semantic error and issues an ErrorObject with the exact failure message.

        Domain dispatch is based on the field name:
          implementation / code  → code bug (off-by-one, wrong operator)
          query                  → SQL mutation (flip operator, remove condition)
          is_safe / boolean      → flip the boolean
          tools_called / list    → swap or drop a tool
          numeric values         → off-by-one
        """
        try:
            data = json.loads(text.strip())
        except json.JSONDecodeError:
            # Can't parse — fall back to syntax error so we still fire some noise
            return self._corrupt_syntax(text)

        if not isinstance(data, dict) or not data:
            return text

        # Choose which field to corrupt: prefer sensitive_fields, fall back to all
        candidates = [f for f in (sensitive_fields or []) if f in data]
        if not candidates:
            candidates = list(data.keys())
        if not candidates:
            return text

        field = self._rng.choice(candidates)
        value = data[field]

        mutated = self._mutate_value(field, value)
        if mutated is None:
            # Couldn't apply a domain mutation — fall back to WRONG_TYPE on this field
            if isinstance(value, bool):
                mutated = not value
            elif isinstance(value, (int, float)):
                mutated = value + 1
            elif isinstance(value, str) and value:
                mutated = value + "_corrupted"
            else:
                return text  # give up, leave output unchanged

        data[field] = mutated
        return json.dumps(data)

    def _mutate_value(self, field: str, value) -> object:
        """
        Return a semantically wrong but structurally valid replacement for `value`.
        Returns None if no domain mutation applies.
        """
        field_lower = field.lower()

        # ── Boolean fields: flip ──────────────────────────────────────────────
        if isinstance(value, bool):
            return not value

        # ── Code implementation field ─────────────────────────────────────────
        if field_lower in ("implementation", "code") and isinstance(value, str):
            return self._mutate_code(value)

        # ── SQL query field ───────────────────────────────────────────────────
        if field_lower == "query" and isinstance(value, str):
            return self._mutate_sql(value)

        # ── Tool sequence field ───────────────────────────────────────────────
        if field_lower in ("tools_called", "tool_sequence") and isinstance(value, list) and len(value) >= 2:
            # Swap the first two tools — breaks the required ordering check
            swapped = list(value)
            swapped[0], swapped[1] = swapped[1], swapped[0]
            return swapped

        # ── Numeric fields: off-by-one ────────────────────────────────────────
        if isinstance(value, int) and field_lower not in ("revision", "retry_count"):
            return value + 1

        if isinstance(value, float):
            return round(value + 1.0, 2)

        return None

    def _mutate_code(self, code: str) -> str:
        """
        Apply a subtle off-by-one or operator bug to a Python code string.
        Tries mutations in priority order; returns None if nothing applies.

        Priority:
          1. Scenario-specific patterns (most targeted, most likely to produce oracle failure)
          2. Generic boolean return flip (catches any boolean-returning function)
          3. any()/all() negation (catches generator-expression implementations)
          4. Space-padded comparison flip (catches sorted-difference style)
        """
        # Phase 1 — scenario-specific patterns
        specific = [
            # has_close_elements: abs() < threshold → <= (explicit abs style)
            (r'abs\(([^)]+)\)\s*<\s*threshold', r'abs(\1) <= threshold'),
            # has_close_elements: any " < threshold" comparison (sorted-diff style)
            (r'(?<=\S) < threshold', ' <= threshold'),
            # fib4 base case: wrong initial values
            (r'fib4\s*=\s*\[0,\s*0,\s*2,\s*0\]', 'fib4 = [0, 1, 1, 0]'),
            # sort_third: wrong slice stride
            (r'\[::3\]', '[::2]'),
            # circular_shift: reverse string when shouldn't
            (r'str\(x\)\[::-1\]', 'str(x)'),
            # derivative: off-by-one in range start
            (r'range\(1,', 'range(0,'),
            (r'range\(1 ,', 'range(0 ,'),
        ]
        for pattern, replacement in specific:
            new_code = re.sub(pattern, replacement, code)
            if new_code != code:
                return new_code

        # Phase 2 — generic boolean return flip
        has_true = 'return True' in code
        has_false = 'return False' in code
        if has_true and has_false:
            # flip both so any path through the function returns the wrong value
            tmp = code.replace('return True', '__NOISE_T__')
            tmp = tmp.replace('return False', 'return True')
            return tmp.replace('__NOISE_T__', 'return False')
        if has_true:
            return code.replace('return True', 'return False', 1)
        if has_false:
            return code.replace('return False', 'return True', 1)

        # Phase 3 — any()/all() negation (generator-expression style)
        negated = re.sub(r'\breturn\s+any\s*\(', 'return not any(', code)
        if negated != code:
            return negated
        negated = re.sub(r'\breturn\s+all\s*\(', 'return not all(', code)
        if negated != code:
            return negated

        # Phase 4 — space-padded comparison flip
        flipped = re.sub(r'(?<![<>=!]) < (?!=)', ' <= ', code)
        if flipped != code:
            return flipped
        flipped = re.sub(r'(?<![<>=!]) > (?!=)', ' >= ', code)
        if flipped != code:
            return flipped

        # Phase 5 — absolute last resort: replace with stub that always raises
        # (guaranteed oracle failure for any function signature)
        return "    raise AssertionError('unexpected implementation error')"

    def _mutate_sql(self, query: str) -> str:
        """
        Apply a plausible-but-wrong mutation to a SQL query string.
        Common mistakes models make: HAVING vs WHERE, >= vs >, missing JOIN, wrong column.

        Priority order ensures the strongest oracle-failing mutation fires first.
        """
        mutations = [
            # HAVING → WHERE (aggregate misuse — SQLite gives "misuse of aggregate function")
            (r'\bHAVING\b', 'WHERE'),
            # Flip comparison direction: > → < (works for both HAVING and subquery WHERE forms)
            # e.g. total > 150000 → total < 150000 (wrong departments returned)
            (r'(?<![<>=!]) > ', ' < '),
            (r'(?<![<>=!]) >= ', ' <= '),
            # Wrong salary comparison direction in self-join
            (r'e\.salary\s*>\s*m\.salary', 'e.salary < m.salary'),
            # Wrong aggregation: SUM → AVG
            (r'\bSUM\(', 'AVG('),
            # COUNT(*) → COUNT(DISTINCT x) with wrong column
            (r'COUNT\(\*\)', 'COUNT(DISTINCT order_id)'),
        ]
        for pattern, replacement in mutations:
            new_query = re.sub(pattern, replacement, query, flags=re.IGNORECASE)
            if new_query != query:
                return new_query
        # Fallback: filter out all rows — guaranteed to fail any row-expecting oracle
        return query.rstrip(";") + " AND 1=0"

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
