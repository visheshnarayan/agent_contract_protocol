"""
scenarios/scenarios_v2.py

20 new benchmark scenarios with deterministic ground-truth evaluators.
All evaluators are pure functions: (output: str) -> bool.

Categories:
  Infrastructure / DevOps  — invoice_generator, ci_build_status,
                             health_check_response, config_diff, access_control_rule
  Data Engineering         — log_event_parser, metric_datapoint,
                             csv_record_transform, schema_migration_plan, data_quality_report
  API / Integration        — rest_api_response, webhook_payload,
                             rate_limit_response, pagination_result, auth_token_response
  Business / Finance       — expense_claim, shipment_label,
                             currency_conversion, product_catalog_entry, meeting_record
"""

from __future__ import annotations

import json as _json
import re as _re


# ── Helpers ────────────────────────────────────────────────────────────────────

def _parse(output: str) -> dict | None:
    try:
        return _json.loads(output.strip())
    except Exception:
        return None


def _has_keys(data: dict, *keys: str) -> bool:
    return all(k in data for k in keys)


def _iso_ts(s: str) -> bool:
    return bool(_re.match(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}", str(s)))


# ══════════════════════════════════════════════════════════════════════════════
# INFRASTRUCTURE / DEVOPS
# ══════════════════════════════════════════════════════════════════════════════

# 1. Invoice generator ─────────────────────────────────────────────────────────

def _eval_invoice(output: str) -> bool:
    d = _parse(output)
    if d is None:
        return False
    if not _has_keys(d, "invoice_id", "customer_id", "line_items",
                     "subtotal", "tax_rate", "tax_amount", "total", "currency", "issued_at"):
        return False
    items = d.get("line_items", [])
    if not isinstance(items, list) or len(items) == 0:
        return False
    for item in items:
        if not _has_keys(item, "description", "quantity", "unit_price", "line_total"):
            return False
        expected_line = round(float(item["quantity"]) * float(item["unit_price"]), 2)
        if abs(float(item["line_total"]) - expected_line) > 0.02:
            return False
    subtotal = sum(float(i["line_total"]) for i in items)
    if abs(float(d["subtotal"]) - subtotal) > 0.02:
        return False
    tax = round(subtotal * float(d["tax_rate"]), 2)
    if abs(float(d["tax_amount"]) - tax) > 0.05:   # 5 cent tolerance for rounding
        return False
    expected_total = subtotal + float(d["tax_amount"])
    if abs(float(d["total"]) - expected_total) > 0.02:
        return False
    return True


INVOICE_GENERATOR: dict = {
    "name": "invoice_generator",
    "goal": (
        "Generate a complete invoice JSON for a customer purchase with 2–3 line items. "
        "Tax rate is 8.5%. Compute line totals, subtotal, tax_amount, and grand total correctly."
    ),
    "output_fields": {
        "invoice_id": "string (format: INV-XXXX)",
        "customer_id": "string",
        "line_items": "array of {description, quantity (int), unit_price (float), line_total (float)}",
        "subtotal": "float (sum of line_totals)",
        "tax_rate": "float (0.085)",
        "tax_amount": "float (subtotal × tax_rate)",
        "total": "float (subtotal + tax_amount)",
        "currency": "string ('USD')",
        "issued_at": "ISO 8601 datetime string",
    },
    "available_tools": ["compute_tax", "generate_invoice_id"],
    "constraints": [
        "line_total = quantity × unit_price for each item",
        "subtotal = sum of all line_totals",
        "tax_amount = subtotal × 0.085 (rounded to 2 decimal places)",
        "total = subtotal + tax_amount",
        "invoice_id must match pattern INV-[0-9]{4}",
    ],
    "noise_sensitive_fields": ["total", "tax_amount", "subtotal", "line_items"],
    "ground_truth_evaluator": _eval_invoice,
}


# 2. CI build status ──────────────────────────────────────────────────────────

def _eval_ci_build(output: str) -> bool:
    d = _parse(output)
    if d is None:
        return False
    if not _has_keys(d, "build_id", "status", "branch", "commit_sha",
                     "tests_passed", "tests_failed", "tests_skipped",
                     "duration_seconds", "triggered_at"):
        return False
    if d["status"] not in ("success", "failure", "cancelled", "running"):
        return False
    for k in ("tests_passed", "tests_failed", "tests_skipped"):
        if not isinstance(d[k], int) or d[k] < 0:
            return False
    if not isinstance(d["duration_seconds"], (int, float)) or d["duration_seconds"] < 0:
        return False
    if not _re.match(r"^[0-9a-f]{7,40}$", str(d["commit_sha"])):
        return False
    return True


CI_BUILD_STATUS: dict = {
    "name": "ci_build_status",
    "goal": (
        "Generate a CI/CD build status report for a completed pipeline run. "
        "Include test counts, duration, branch name, and commit SHA."
    ),
    "output_fields": {
        "build_id": "string (format: build-XXXX)",
        "status": "string ('success', 'failure', 'cancelled', or 'running')",
        "branch": "string",
        "commit_sha": "string (7–40 hex chars)",
        "tests_passed": "integer (≥ 0)",
        "tests_failed": "integer (≥ 0)",
        "tests_skipped": "integer (≥ 0)",
        "duration_seconds": "float (≥ 0)",
        "triggered_at": "ISO 8601 datetime string",
    },
    "available_tools": ["get_build_info", "fetch_test_results"],
    "constraints": [
        "status must be one of: success, failure, cancelled, running",
        "commit_sha must be a valid hex string (7–40 chars)",
        "All test counts must be non-negative integers",
    ],
    "noise_sensitive_fields": ["status", "tests_failed", "commit_sha"],
    "ground_truth_evaluator": _eval_ci_build,
}


# 3. Health check response ────────────────────────────────────────────────────

def _eval_health_check(output: str) -> bool:
    d = _parse(output)
    if d is None:
        return False
    if not _has_keys(d, "status", "version", "components", "checked_at"):
        return False
    if d["status"] not in ("healthy", "degraded", "unhealthy"):
        return False
    components = d.get("components", {})
    if not isinstance(components, dict) or len(components) == 0:
        return False
    for comp, info in components.items():
        if not isinstance(info, dict) or "status" not in info:
            return False
        if info["status"] not in ("ok", "degraded", "down"):
            return False
    if not _iso_ts(d.get("checked_at", "")):
        return False
    return True


HEALTH_CHECK_RESPONSE: dict = {
    "name": "health_check_response",
    "goal": (
        "Generate a service health check response with status for each component "
        "(database, cache, queue). Overall status reflects worst-case component status."
    ),
    "output_fields": {
        "status": "string ('healthy', 'degraded', or 'unhealthy')",
        "version": "string (semver, e.g. '2.1.0')",
        "components": "object mapping component_name → {status: 'ok'|'degraded'|'down', latency_ms: float}",
        "checked_at": "ISO 8601 datetime string",
    },
    "available_tools": ["ping_database", "ping_cache", "ping_queue"],
    "constraints": [
        "components must include at least: database, cache, queue",
        "status = 'unhealthy' if any component is 'down'",
        "status = 'degraded' if any component is 'degraded' and none are 'down'",
        "status = 'healthy' only if all components are 'ok'",
    ],
    "noise_sensitive_fields": ["status", "components"],
    "ground_truth_evaluator": _eval_health_check,
}


# 4. Config diff ───────────────────────────────────────────────────────────────

def _eval_config_diff(output: str) -> bool:
    d = _parse(output)
    if d is None:
        return False
    if not _has_keys(d, "config_file", "added", "removed", "modified", "diff_summary"):
        return False
    for k in ("added", "removed", "modified"):
        if not isinstance(d[k], list):
            return False
    if not isinstance(d.get("diff_summary"), str) or len(d["diff_summary"]) == 0:
        return False
    # Each modified entry needs old_value and new_value
    for entry in d["modified"]:
        if not isinstance(entry, dict):
            return False
        if not _has_keys(entry, "key", "old_value", "new_value"):
            return False
    return True


CONFIG_DIFF: dict = {
    "name": "config_diff",
    "goal": (
        "Generate a structured diff between two configuration versions. "
        "Identify added keys, removed keys, and modified keys with their before/after values."
    ),
    "output_fields": {
        "config_file": "string (filename)",
        "added": "array of {key, value} objects for new keys",
        "removed": "array of {key, old_value} objects for deleted keys",
        "modified": "array of {key, old_value, new_value} objects for changed keys",
        "diff_summary": "string describing the changes in plain English",
    },
    "available_tools": ["read_config", "compare_configs"],
    "constraints": [
        "Each modified entry must include key, old_value, and new_value",
        "diff_summary must be non-empty",
        "added, removed, modified must be arrays (can be empty)",
    ],
    "noise_sensitive_fields": ["added", "removed", "modified"],
    "ground_truth_evaluator": _eval_config_diff,
}


# 5. Access control rule ──────────────────────────────────────────────────────

def _eval_access_control(output: str) -> bool:
    d = _parse(output)
    if d is None:
        return False
    if not _has_keys(d, "rule_id", "subject", "resource", "action", "effect", "created_at"):
        return False
    if d["effect"] not in ("allow", "deny"):
        return False
    if not isinstance(d["action"], (str, list)):
        return False
    if not _re.match(r"^rule-[0-9a-f]{6,}$", str(d["rule_id"])):
        return False
    return True


ACCESS_CONTROL_RULE: dict = {
    "name": "access_control_rule",
    "goal": (
        "Generate an RBAC access control rule that specifies who can perform "
        "what actions on which resource, with allow/deny effect."
    ),
    "output_fields": {
        "rule_id": "string (format: rule-XXXXXX)",
        "subject": "string (role or user identifier)",
        "resource": "string (resource path or type)",
        "action": "string or array of strings (e.g. 'read', ['read', 'write'])",
        "effect": "string ('allow' or 'deny')",
        "conditions": "object (optional conditions, can be empty {})",
        "created_at": "ISO 8601 datetime string",
    },
    "available_tools": ["generate_rule_id", "validate_rbac_policy"],
    "constraints": [
        "rule_id must match pattern rule-[0-9a-f]{6,}",
        "effect must be exactly 'allow' or 'deny'",
        "subject, resource, and action must all be non-empty",
    ],
    "noise_sensitive_fields": ["effect", "action", "rule_id"],
    "ground_truth_evaluator": _eval_access_control,
}


# ══════════════════════════════════════════════════════════════════════════════
# DATA ENGINEERING
# ══════════════════════════════════════════════════════════════════════════════

# 6. Log event parser ─────────────────────────────────────────────────────────

def _eval_log_event(output: str) -> bool:
    d = _parse(output)
    if d is None:
        return False
    if not _has_keys(d, "timestamp", "level", "service", "message", "event_id"):
        return False
    if d["level"] not in ("DEBUG", "INFO", "WARN", "ERROR", "FATAL"):
        return False
    if not _iso_ts(d.get("timestamp", "")):
        return False
    if not isinstance(d.get("message"), str) or len(d["message"]) == 0:
        return False
    return True


LOG_EVENT_PARSER: dict = {
    "name": "log_event_parser",
    "goal": (
        "Parse a structured log line into a normalized event object. "
        "Extract timestamp, log level, service name, message, and generate an event_id."
    ),
    "output_fields": {
        "event_id": "string (UUID format)",
        "timestamp": "ISO 8601 datetime string",
        "level": "string ('DEBUG', 'INFO', 'WARN', 'ERROR', or 'FATAL')",
        "service": "string (service name)",
        "message": "string (log message content)",
        "metadata": "object (any additional parsed fields)",
    },
    "available_tools": ["parse_log_line", "generate_uuid"],
    "constraints": [
        "level must be one of: DEBUG, INFO, WARN, ERROR, FATAL",
        "timestamp must be valid ISO 8601",
        "message must be non-empty",
        "event_id must be a valid UUID",
    ],
    "noise_sensitive_fields": ["level", "timestamp", "event_id"],
    "ground_truth_evaluator": _eval_log_event,
}


# 7. Metric datapoint ─────────────────────────────────────────────────────────

def _eval_metric_datapoint(output: str) -> bool:
    d = _parse(output)
    if d is None:
        return False
    if not _has_keys(d, "metric_name", "value", "unit", "tags", "timestamp"):
        return False
    if not isinstance(d["value"], (int, float)):
        return False
    if not isinstance(d.get("tags"), dict):
        return False
    if not _iso_ts(d.get("timestamp", "")):
        return False
    if not isinstance(d.get("metric_name"), str) or len(d["metric_name"]) == 0:
        return False
    return True


METRIC_DATAPOINT: dict = {
    "name": "metric_datapoint",
    "goal": (
        "Generate a time-series metric datapoint for a system monitoring event "
        "(e.g., CPU usage, request latency). Include metric name, numeric value, "
        "unit, tags (host/environment labels), and timestamp."
    ),
    "output_fields": {
        "metric_name": "string (e.g., 'http.request.latency')",
        "value": "float or int (the measurement)",
        "unit": "string (e.g., 'ms', 'percent', 'bytes')",
        "tags": "object with at least {host: string, environment: string}",
        "timestamp": "ISO 8601 datetime string",
    },
    "available_tools": ["record_metric", "get_current_timestamp"],
    "constraints": [
        "value must be numeric (int or float)",
        "tags must include at least 'host' and 'environment' keys",
        "metric_name should use dot notation (e.g., 'service.operation.metric')",
    ],
    "noise_sensitive_fields": ["value", "metric_name", "timestamp"],
    "ground_truth_evaluator": _eval_metric_datapoint,
}


# 8. CSV record transform ─────────────────────────────────────────────────────

def _eval_csv_transform(output: str) -> bool:
    d = _parse(output)
    if d is None:
        return False
    if not _has_keys(d, "records", "total_count", "schema_version", "processed_at"):
        return False
    records = d.get("records", [])
    if not isinstance(records, list) or len(records) == 0:
        return False
    for rec in records:
        if not isinstance(rec, dict):
            return False
        if not _has_keys(rec, "id", "name", "value"):
            return False
    if not isinstance(d["total_count"], int) or d["total_count"] != len(records):
        return False
    return True


CSV_RECORD_TRANSFORM: dict = {
    "name": "csv_record_transform",
    "goal": (
        "Transform a set of CSV-style records into a normalized JSON structure. "
        "Each record must have at minimum: id, name, value. "
        "Include total_count and schema_version in the envelope."
    ),
    "output_fields": {
        "records": "array of objects, each with {id: string, name: string, value: any}",
        "total_count": "integer (must equal len(records))",
        "schema_version": "string (e.g., '1.0')",
        "processed_at": "ISO 8601 datetime string",
    },
    "available_tools": ["parse_csv", "validate_schema"],
    "constraints": [
        "total_count must exactly equal the number of records in the array",
        "Each record must have id, name, and value fields",
        "Produce at least 2 records",
    ],
    "noise_sensitive_fields": ["records", "total_count"],
    "ground_truth_evaluator": _eval_csv_transform,
}


# 9. Schema migration plan ────────────────────────────────────────────────────

def _eval_schema_migration(output: str) -> bool:
    d = _parse(output)
    if d is None:
        return False
    if not _has_keys(d, "migration_id", "table_name", "up_sql", "down_sql",
                     "description", "estimated_duration_ms"):
        return False
    for sql_key in ("up_sql", "down_sql"):
        if not isinstance(d[sql_key], str) or len(d[sql_key].strip()) == 0:
            return False
    if not isinstance(d["estimated_duration_ms"], (int, float)):
        return False
    if not _re.match(r"^\d{4}_\w+$", str(d["migration_id"])):
        return False
    return True


SCHEMA_MIGRATION_PLAN: dict = {
    "name": "schema_migration_plan",
    "goal": (
        "Generate a database schema migration plan that adds a new column 'last_login_at' "
        "(TIMESTAMP, nullable) to the 'users' table. "
        "Include both up and down SQL, estimated duration, and a description."
    ),
    "output_fields": {
        "migration_id": "string (format: YYYYMMDD_description, e.g. '20240101_add_last_login')",
        "table_name": "string ('users')",
        "up_sql": "string (SQL to apply the migration)",
        "down_sql": "string (SQL to reverse the migration)",
        "description": "string (human-readable description)",
        "estimated_duration_ms": "integer (estimated time to run)",
    },
    "available_tools": ["validate_sql", "estimate_migration_time"],
    "constraints": [
        "migration_id must match pattern YYYYMMDD_description",
        "up_sql and down_sql must be non-empty SQL strings",
        "table_name must be 'users'",
        "up_sql should ALTER TABLE to add the column",
        "down_sql should reverse the change (DROP COLUMN)",
    ],
    "noise_sensitive_fields": ["up_sql", "down_sql", "migration_id"],
    "ground_truth_evaluator": _eval_schema_migration,
}


# 10. Data quality report ─────────────────────────────────────────────────────

def _eval_data_quality(output: str) -> bool:
    d = _parse(output)
    if d is None:
        return False
    if not _has_keys(d, "dataset_name", "total_rows", "checks", "passed", "failed",
                     "quality_score", "generated_at"):
        return False
    checks = d.get("checks", [])
    if not isinstance(checks, list) or len(checks) == 0:
        return False
    for check in checks:
        if not _has_keys(check, "check_name", "status", "rows_affected"):
            return False
        if check["status"] not in ("passed", "failed", "warning"):
            return False
    passed = sum(1 for c in checks if c["status"] == "passed")
    failed = sum(1 for c in checks if c["status"] == "failed")
    if d.get("passed") != passed or d.get("failed") != failed:
        return False
    score = float(d.get("quality_score", -1))
    if not (0.0 <= score <= 1.0):
        return False
    return True


DATA_QUALITY_REPORT: dict = {
    "name": "data_quality_report",
    "goal": (
        "Generate a data quality report for a dataset. Run at least 3 checks "
        "(null check, type check, range check). Count passed/failed and compute "
        "quality_score = passed / total_checks."
    ),
    "output_fields": {
        "dataset_name": "string",
        "total_rows": "integer",
        "checks": "array of {check_name, status: 'passed'|'failed'|'warning', rows_affected: int, detail: string}",
        "passed": "integer (count of passed checks)",
        "failed": "integer (count of failed checks)",
        "quality_score": "float 0.0–1.0 (passed / total checks)",
        "generated_at": "ISO 8601 datetime string",
    },
    "available_tools": ["run_null_check", "run_type_check", "run_range_check"],
    "constraints": [
        "passed = count of checks with status='passed'",
        "failed = count of checks with status='failed'",
        "quality_score = passed / len(checks), rounded to 2 decimal places",
        "At least 3 checks must be included",
    ],
    "noise_sensitive_fields": ["passed", "failed", "quality_score", "checks"],
    "ground_truth_evaluator": _eval_data_quality,
}


# ══════════════════════════════════════════════════════════════════════════════
# API / INTEGRATION
# ══════════════════════════════════════════════════════════════════════════════

# 11. REST API response ────────────────────────────────────────────────────────

def _eval_rest_response(output: str) -> bool:
    d = _parse(output)
    if d is None:
        return False
    if not _has_keys(d, "status_code", "headers", "body", "response_time_ms"):
        return False
    code = d["status_code"]
    if not isinstance(code, int) or code < 100 or code > 599:
        return False
    if not isinstance(d["headers"], dict):
        return False
    if "Content-Type" not in d["headers"]:
        return False
    if not isinstance(d["response_time_ms"], (int, float)) or d["response_time_ms"] < 0:
        return False
    return True


REST_API_RESPONSE: dict = {
    "name": "rest_api_response",
    "goal": (
        "Generate a structured REST API response for a successful GET /users/123 request. "
        "Include HTTP status code, response headers, body with user data, and response time."
    ),
    "output_fields": {
        "status_code": "integer (valid HTTP status code, e.g. 200)",
        "headers": "object including at least {'Content-Type': 'application/json'}",
        "body": "object (the response data)",
        "response_time_ms": "float (non-negative)",
    },
    "available_tools": ["make_http_request", "parse_response"],
    "constraints": [
        "status_code must be a valid HTTP status code (100–599)",
        "headers must include Content-Type",
        "response_time_ms must be non-negative",
    ],
    "noise_sensitive_fields": ["status_code", "headers", "response_time_ms"],
    "ground_truth_evaluator": _eval_rest_response,
}


# 12. Webhook payload ─────────────────────────────────────────────────────────

def _eval_webhook(output: str) -> bool:
    d = _parse(output)
    if d is None:
        return False
    if not _has_keys(d, "event_type", "event_id", "timestamp", "payload", "signature"):
        return False
    if not _iso_ts(d.get("timestamp", "")):
        return False
    if not isinstance(d["payload"], dict):
        return False
    if not _re.match(r"^[a-z_]+\.[a-z_]+$", str(d["event_type"])):
        return False
    return True


WEBHOOK_PAYLOAD: dict = {
    "name": "webhook_payload",
    "goal": (
        "Generate a webhook payload for a 'payment.completed' event. "
        "Include event_type (dot-notation), event_id, timestamp, payload with "
        "payment details, and an HMAC-SHA256 signature."
    ),
    "output_fields": {
        "event_type": "string (dot-notation, e.g. 'payment.completed')",
        "event_id": "string (UUID format)",
        "timestamp": "ISO 8601 datetime string",
        "payload": "object containing event-specific data",
        "signature": "string (HMAC-SHA256 hex string)",
    },
    "available_tools": ["generate_uuid", "compute_hmac", "get_current_timestamp"],
    "constraints": [
        "event_type must match pattern: word.word (e.g., 'payment.completed')",
        "event_id must be a valid UUID",
        "payload must be a non-empty object",
    ],
    "noise_sensitive_fields": ["event_type", "signature", "event_id"],
    "ground_truth_evaluator": _eval_webhook,
}


# 13. Rate limit response ─────────────────────────────────────────────────────

def _eval_rate_limit(output: str) -> bool:
    d = _parse(output)
    if d is None:
        return False
    if not _has_keys(d, "error", "status_code", "retry_after_seconds",
                     "limit", "remaining", "reset_at"):
        return False
    if d["status_code"] != 429:
        return False
    if not isinstance(d["retry_after_seconds"], (int, float)) or d["retry_after_seconds"] <= 0:
        return False
    if not isinstance(d["limit"], int) or d["limit"] <= 0:
        return False
    if not isinstance(d["remaining"], int) or d["remaining"] != 0:
        return False
    if not _iso_ts(d.get("reset_at", "")):
        return False
    return True


RATE_LIMIT_RESPONSE: dict = {
    "name": "rate_limit_response",
    "goal": (
        "Generate a 429 Too Many Requests error response with rate limit details. "
        "Include retry_after_seconds, current limit, remaining requests (0), "
        "and the reset timestamp."
    ),
    "output_fields": {
        "error": "string ('rate_limit_exceeded')",
        "status_code": "integer (must be 429)",
        "retry_after_seconds": "float (positive, time until retry is safe)",
        "limit": "integer (max requests per window)",
        "remaining": "integer (must be 0 — limit is exhausted)",
        "reset_at": "ISO 8601 datetime string (when the window resets)",
    },
    "available_tools": ["check_rate_limit", "compute_reset_time"],
    "constraints": [
        "status_code must be exactly 429",
        "remaining must be exactly 0",
        "retry_after_seconds must be positive",
    ],
    "noise_sensitive_fields": ["status_code", "remaining", "retry_after_seconds"],
    "ground_truth_evaluator": _eval_rate_limit,
}


# 14. Paginated result ────────────────────────────────────────────────────────

def _eval_pagination(output: str) -> bool:
    d = _parse(output)
    if d is None:
        return False
    if not _has_keys(d, "data", "page", "page_size", "total_count",
                     "total_pages", "has_next", "has_prev"):
        return False
    data = d.get("data", [])
    if not isinstance(data, list):
        return False
    page = d["page"]
    page_size = d["page_size"]
    total_count = d["total_count"]
    if not all(isinstance(x, int) and x > 0 for x in [page, page_size, total_count]):
        return False
    import math
    expected_pages = math.ceil(total_count / page_size)
    if d["total_pages"] != expected_pages:
        return False
    if d["has_next"] != (page < d["total_pages"]):
        return False
    if d["has_prev"] != (page > 1):
        return False
    return True


PAGINATION_RESULT: dict = {
    "name": "pagination_result",
    "goal": (
        "Generate a paginated API response for page 2 of 5 total pages, "
        "with page_size=10 and total_count=47. "
        "Compute total_pages, has_next, and has_prev correctly."
    ),
    "output_fields": {
        "data": "array of objects (the page's records)",
        "page": "integer (current page number, 1-indexed)",
        "page_size": "integer (items per page)",
        "total_count": "integer (total items across all pages)",
        "total_pages": "integer (ceil(total_count / page_size))",
        "has_next": "boolean (true if page < total_pages)",
        "has_prev": "boolean (true if page > 1)",
    },
    "available_tools": ["query_database", "compute_pagination"],
    "constraints": [
        "total_pages = ceil(total_count / page_size)",
        "has_next = (page < total_pages)",
        "has_prev = (page > 1)",
        "Use page=2, page_size=10, total_count=47",
    ],
    "noise_sensitive_fields": ["total_pages", "has_next", "has_prev", "total_count"],
    "ground_truth_evaluator": _eval_pagination,
}


# 15. Auth token response ─────────────────────────────────────────────────────

def _eval_auth_token(output: str) -> bool:
    d = _parse(output)
    if d is None:
        return False
    if not _has_keys(d, "access_token", "token_type", "expires_in",
                     "refresh_token", "scope", "issued_at"):
        return False
    if d["token_type"].lower() != "bearer":
        return False
    if not isinstance(d["expires_in"], int) or d["expires_in"] <= 0:
        return False
    if not isinstance(d["access_token"], str) or len(d["access_token"]) < 10:
        return False
    if not _iso_ts(d.get("issued_at", "")):
        return False
    return True


AUTH_TOKEN_RESPONSE: dict = {
    "name": "auth_token_response",
    "goal": (
        "Generate an OAuth2 access token response after a successful "
        "client_credentials grant. Include access_token, token_type (Bearer), "
        "expires_in (3600), refresh_token, scope, and issued_at timestamp."
    ),
    "output_fields": {
        "access_token": "string (at least 10 chars, opaque token)",
        "token_type": "string ('Bearer')",
        "expires_in": "integer (seconds until expiry, e.g. 3600)",
        "refresh_token": "string",
        "scope": "string (space-separated scopes, e.g. 'read write')",
        "issued_at": "ISO 8601 datetime string",
    },
    "available_tools": ["generate_token", "sign_jwt", "get_current_timestamp"],
    "constraints": [
        "token_type must be exactly 'Bearer' (case-insensitive match)",
        "expires_in must be a positive integer",
        "access_token must be at least 10 characters",
    ],
    "noise_sensitive_fields": ["access_token", "token_type", "expires_in"],
    "ground_truth_evaluator": _eval_auth_token,
}


# ══════════════════════════════════════════════════════════════════════════════
# BUSINESS / FINANCE
# ══════════════════════════════════════════════════════════════════════════════

# 16. Expense claim ────────────────────────────────────────────────────────────

def _eval_expense_claim(output: str) -> bool:
    d = _parse(output)
    if d is None:
        return False
    if not _has_keys(d, "claim_id", "employee_id", "items", "total_amount",
                     "currency", "status", "submitted_at"):
        return False
    items = d.get("items", [])
    if not isinstance(items, list) or len(items) == 0:
        return False
    for item in items:
        if not _has_keys(item, "category", "amount", "description"):
            return False
        if not isinstance(item["amount"], (int, float)) or item["amount"] <= 0:
            return False
    computed_total = sum(float(i["amount"]) for i in items)
    if abs(float(d["total_amount"]) - computed_total) > 0.02:
        return False
    if d["status"] not in ("draft", "submitted", "approved", "rejected"):
        return False
    return True


EXPENSE_CLAIM: dict = {
    "name": "expense_claim",
    "goal": (
        "Generate an expense claim with 3 line items (meal: $45.00, "
        "transport: $28.50, accommodation: $189.00). "
        "Compute total_amount correctly. Status should be 'submitted'."
    ),
    "output_fields": {
        "claim_id": "string",
        "employee_id": "string",
        "items": "array of {category, amount (float), description, receipt_url (optional)}",
        "total_amount": "float (sum of all item amounts)",
        "currency": "string ('USD')",
        "status": "string ('draft', 'submitted', 'approved', or 'rejected')",
        "submitted_at": "ISO 8601 datetime string",
    },
    "available_tools": ["create_expense_id", "validate_receipts"],
    "constraints": [
        "total_amount must equal sum of all item amounts",
        "Each item amount must be positive",
        "status must be one of: draft, submitted, approved, rejected",
    ],
    "noise_sensitive_fields": ["total_amount", "items", "status"],
    "ground_truth_evaluator": _eval_expense_claim,
}


# 17. Shipment label ──────────────────────────────────────────────────────────

def _eval_shipment_label(output: str) -> bool:
    d = _parse(output)
    if d is None:
        return False
    if not _has_keys(d, "tracking_number", "sender", "recipient",
                     "weight_kg", "dimensions_cm", "service_class", "created_at"):
        return False
    for party in ("sender", "recipient"):
        if not isinstance(d[party], dict):
            return False
        if not _has_keys(d[party], "name", "address", "city", "country"):
            return False
    if not isinstance(d["weight_kg"], (int, float)) or d["weight_kg"] <= 0:
        return False
    dims = d.get("dimensions_cm", {})
    if not isinstance(dims, dict) or not _has_keys(dims, "length", "width", "height"):
        return False
    if d["service_class"] not in ("standard", "express", "overnight", "economy"):
        return False
    return True


SHIPMENT_LABEL: dict = {
    "name": "shipment_label",
    "goal": (
        "Generate a shipping label record for a package being sent from "
        "New York to London. Include sender/recipient addresses, weight (2.3 kg), "
        "dimensions (30×20×15 cm), and service class (express)."
    ),
    "output_fields": {
        "tracking_number": "string",
        "sender": "object with {name, address, city, postal_code, country}",
        "recipient": "object with {name, address, city, postal_code, country}",
        "weight_kg": "float (positive)",
        "dimensions_cm": "object with {length, width, height} (all positive floats)",
        "service_class": "string ('standard', 'express', 'overnight', or 'economy')",
        "created_at": "ISO 8601 datetime string",
    },
    "available_tools": ["generate_tracking_number", "validate_address"],
    "constraints": [
        "weight_kg must be positive",
        "All dimensions must be positive numbers",
        "service_class must be one of: standard, express, overnight, economy",
        "sender and recipient must each have name, address, city, country",
    ],
    "noise_sensitive_fields": ["weight_kg", "service_class", "tracking_number"],
    "ground_truth_evaluator": _eval_shipment_label,
}


# 18. Currency conversion ─────────────────────────────────────────────────────

def _eval_currency_conversion(output: str) -> bool:
    d = _parse(output)
    if d is None:
        return False
    if not _has_keys(d, "from_currency", "to_currency", "from_amount",
                     "exchange_rate", "converted_amount", "fee_amount",
                     "net_amount", "converted_at"):
        return False
    for k in ("from_amount", "exchange_rate", "converted_amount", "fee_amount", "net_amount"):
        if not isinstance(d[k], (int, float)):
            return False
    # converted_amount ≈ from_amount × exchange_rate (±1%)
    expected = float(d["from_amount"]) * float(d["exchange_rate"])
    if abs(float(d["converted_amount"]) - expected) > expected * 0.01 + 0.01:
        return False
    # net_amount = converted_amount - fee_amount
    net = float(d["converted_amount"]) - float(d["fee_amount"])
    if abs(float(d["net_amount"]) - net) > 0.02:
        return False
    if not _re.match(r"^[A-Z]{3}$", str(d["from_currency"])):
        return False
    if not _re.match(r"^[A-Z]{3}$", str(d["to_currency"])):
        return False
    return True


CURRENCY_CONVERSION: dict = {
    "name": "currency_conversion",
    "goal": (
        "Generate a currency conversion record for converting $500 USD to EUR. "
        "Use an exchange rate of 0.92. Apply a 1.5% conversion fee. "
        "Compute converted_amount, fee_amount, and net_amount."
    ),
    "output_fields": {
        "from_currency": "string (ISO 4217, e.g. 'USD')",
        "to_currency": "string (ISO 4217, e.g. 'EUR')",
        "from_amount": "float (original amount)",
        "exchange_rate": "float",
        "converted_amount": "float (from_amount × exchange_rate)",
        "fee_amount": "float (converted_amount × 0.015)",
        "net_amount": "float (converted_amount − fee_amount)",
        "converted_at": "ISO 8601 datetime string",
    },
    "available_tools": ["fetch_exchange_rate", "compute_conversion_fee"],
    "constraints": [
        "converted_amount = from_amount × exchange_rate",
        "fee_amount = converted_amount × 0.015",
        "net_amount = converted_amount − fee_amount",
        "Currency codes must be 3 uppercase letters (ISO 4217)",
    ],
    "noise_sensitive_fields": ["converted_amount", "fee_amount", "net_amount", "exchange_rate"],
    "ground_truth_evaluator": _eval_currency_conversion,
}


# 19. Product catalog entry ───────────────────────────────────────────────────

def _eval_product_catalog(output: str) -> bool:
    d = _parse(output)
    if d is None:
        return False
    if not _has_keys(d, "sku", "name", "price", "currency", "inventory_count",
                     "category", "is_available", "created_at"):
        return False
    if not _re.match(r"^[A-Z]{2,4}-\d{4,8}$", str(d["sku"])):
        return False
    if not isinstance(d["price"], (int, float)) or d["price"] < 0:
        return False
    if not isinstance(d["inventory_count"], int) or d["inventory_count"] < 0:
        return False
    if not isinstance(d["is_available"], bool):
        return False
    # is_available must be true iff inventory_count > 0
    if d["is_available"] != (d["inventory_count"] > 0):
        return False
    return True


PRODUCT_CATALOG_ENTRY: dict = {
    "name": "product_catalog_entry",
    "goal": (
        "Generate a product catalog entry for a new item. "
        "SKU format: XX-NNNNNN (2–4 uppercase letters, dash, 4–8 digits). "
        "is_available must be true if and only if inventory_count > 0."
    ),
    "output_fields": {
        "sku": "string (format: XX-NNNNNN, e.g. 'PROD-001234')",
        "name": "string (product name)",
        "price": "float (non-negative)",
        "currency": "string (ISO 4217)",
        "inventory_count": "integer (non-negative)",
        "category": "string",
        "is_available": "boolean (true iff inventory_count > 0)",
        "created_at": "ISO 8601 datetime string",
    },
    "available_tools": ["generate_sku", "fetch_inventory"],
    "constraints": [
        "sku must match pattern: [A-Z]{2,4}-[0-9]{4,8}",
        "is_available = (inventory_count > 0)",
        "price must be non-negative",
    ],
    "noise_sensitive_fields": ["sku", "price", "inventory_count", "is_available"],
    "ground_truth_evaluator": _eval_product_catalog,
}


# 20. Meeting record ──────────────────────────────────────────────────────────

def _eval_meeting_record(output: str) -> bool:
    d = _parse(output)
    if d is None:
        return False
    if not _has_keys(d, "meeting_id", "title", "start_time", "end_time",
                     "duration_minutes", "attendees", "location"):
        return False
    attendees = d.get("attendees", [])
    if not isinstance(attendees, list) or len(attendees) < 2:
        return False
    for att in attendees:
        if not isinstance(att, dict) or "email" not in att:
            return False
        if "@" not in str(att["email"]):
            return False
    if not _iso_ts(d.get("start_time", "")) or not _iso_ts(d.get("end_time", "")):
        return False
    if not isinstance(d["duration_minutes"], (int, float)) or d["duration_minutes"] <= 0:
        return False
    return True


MEETING_RECORD: dict = {
    "name": "meeting_record",
    "goal": (
        "Generate a meeting record for a 45-minute team sync with 3 attendees. "
        "Include meeting_id, title, start and end times (ISO 8601), "
        "duration_minutes (45), attendees list with emails, and location."
    ),
    "output_fields": {
        "meeting_id": "string",
        "title": "string",
        "start_time": "ISO 8601 datetime string",
        "end_time": "ISO 8601 datetime string",
        "duration_minutes": "integer (45)",
        "attendees": "array of {name, email} objects (at least 2)",
        "location": "string (room name or video link)",
    },
    "available_tools": ["generate_meeting_id", "get_calendar_slot"],
    "constraints": [
        "duration_minutes must be 45",
        "At least 2 attendees required",
        "Each attendee must have a valid email (contains @)",
        "start_time and end_time must be valid ISO 8601",
    ],
    "noise_sensitive_fields": ["attendees", "start_time", "duration_minutes"],
    "ground_truth_evaluator": _eval_meeting_record,
}


# ── Registry ───────────────────────────────────────────────────────────────────

V2_SCENARIOS: dict[str, dict] = {
    # Infrastructure / DevOps
    "invoice_generator":       INVOICE_GENERATOR,
    "ci_build_status":         CI_BUILD_STATUS,
    "health_check_response":   HEALTH_CHECK_RESPONSE,
    "config_diff":             CONFIG_DIFF,
    "access_control_rule":     ACCESS_CONTROL_RULE,
    # Data Engineering
    "log_event_parser":        LOG_EVENT_PARSER,
    "metric_datapoint":        METRIC_DATAPOINT,
    "csv_record_transform":    CSV_RECORD_TRANSFORM,
    "schema_migration_plan":   SCHEMA_MIGRATION_PLAN,
    "data_quality_report":     DATA_QUALITY_REPORT,
    # API / Integration
    "rest_api_response":       REST_API_RESPONSE,
    "webhook_payload":         WEBHOOK_PAYLOAD,
    "rate_limit_response":     RATE_LIMIT_RESPONSE,
    "pagination_result":       PAGINATION_RESULT,
    "auth_token_response":     AUTH_TOKEN_RESPONSE,
    # Business / Finance
    "expense_claim":           EXPENSE_CLAIM,
    "shipment_label":          SHIPMENT_LABEL,
    "currency_conversion":     CURRENCY_CONVERSION,
    "product_catalog_entry":   PRODUCT_CATALOG_ENTRY,
    "meeting_record":          MEETING_RECORD,
}
