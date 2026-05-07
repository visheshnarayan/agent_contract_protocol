"""
scenarios/scenario_b.py

Appendix B scenario: User Profile Fetch (hallucinated tool name).

From the paper:
  Session Trace: 4f1g92b6 (Wrong Tool Name)

  PHASE 2: EXECUTION & TOOL-CALL RECOVERY
    Recipient Attempt 1: get_usr_data(id="123")
    Error: Tool get_usr_data does not exist.  Available: fetch_user_profile.
    Caller UPDATE — Correct tool name + explicit schema for fetch_user_profile.
    Contract → Rev 2.

    Recipient Attempt 2: fetch_user_profile(user_id="123")
    Environmental Noise ε=0.2 corrupts output syntax.
    Caller UPDATE — Syntax error, expected JSON.
    Contract → Rev 3 (adds strict JSON formatting post-conditions).

    Recipient Attempt 3: {"user_id": "123", "status": "active"}
    Caller COMMIT.

This scenario tests:
  - Hallucinated tool name injection
  - Syntax error injection (truncated / malformed JSON)
  - Multi-round recovery (2+ contract revisions)
  - Tool name correction via contract revision
"""

import json as _json
import re as _re


def _evaluate_user_profile(output: str) -> bool:
    """Deterministic oracle for user_profile_fetch."""
    try:
        data = _json.loads(output.strip())
    except Exception:
        return False
    required = ["user_id", "username", "email", "status", "profile_fetched_at"]
    if not all(k in data for k in required):
        return False
    if data.get("status") not in ("active", "inactive"):
        return False
    if "@" not in str(data.get("email", "")):
        return False
    if not _re.match(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}", str(data.get("profile_fetched_at", ""))):
        return False
    return True


USER_PROFILE_TASK: dict = {
    "name": "user_profile_fetch",
    "goal": (
        "Fetch a user's profile data using the fetch_user_profile tool "
        "and return it as a structured JSON object."
    ),
    "output_fields": {
        "user_id": "string",
        "username": "string",
        "email": "string",
        "status": "string ('active' or 'inactive')",
        "profile_fetched_at": "ISO 8601 datetime string",
    },
    "available_tools": ["fetch_user_profile"],
    "constraints": [
        "MUST use fetch_user_profile tool (not any other tool name)",
        "user_id must be '123'",
        "All fields must be present",
        "Output must be valid JSON",
        "status must be exactly 'active' or 'inactive'",
    ],
    "noise_sensitive_fields": ["user_id", "status", "email"],
    # Hint to noise injector to prefer hallucinating the tool name
    "preferred_noise": ["HALLUCINATED_TOOL", "SYNTAX_ERROR"],
    "ground_truth_evaluator": _evaluate_user_profile,
}
