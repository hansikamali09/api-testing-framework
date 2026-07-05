"""
API Testing & Validation Framework
Validates application responses, objects, and fields for schema consistency
and edge-case behavior across multiple endpoints.
"""

import json
import os
import sys
from datetime import datetime

sys.path.insert(0, os.path.dirname(__file__) + "/../utils")
from schema_validator import validate_schema
from mock_api import mock_request

SCHEMA_PATH = os.path.join(os.path.dirname(__file__), "../schemas/api_schemas.json")

with open(SCHEMA_PATH) as f:
    SCHEMAS = json.load(f)

# ── Test Result Tracking ─────────────────────────────────────────────────────

results = []

def record(name, passed, details=""):
    status = "PASS" if passed else "FAIL"
    results.append({"test": name, "status": status, "details": details})
    icon = "✅" if passed else "❌"
    print(f"  {icon} [{status}] {name}" + (f" — {details}" if details else ""))


# ── Test Cases ───────────────────────────────────────────────────────────────

def test_user_schema_valid():
    resp = mock_request("GET", "/users/1")
    errors = validate_schema(resp["body"], SCHEMAS["user_schema"])
    record("GET /users/1 — valid user schema", len(errors) == 0, str(errors) if errors else "")

def test_user_not_found_schema():
    resp = mock_request("GET", "/users/999")
    assert resp["status_code"] == 404
    errors = validate_schema(resp["body"], SCHEMAS["error_schema"])
    record("GET /users/999 — 404 error schema", len(errors) == 0, str(errors) if errors else "")

def test_bad_request_missing_field():
    resp = mock_request("GET", "/users/invalid")
    body = resp["body"]
    # 'code' field is intentionally absent — detect missing optional field
    missing_code = "code" not in body
    record("GET /users/invalid — missing optional field detected", missing_code,
           "field 'code' absent as expected" if missing_code else "field 'code' unexpectedly present")

def test_create_user_201():
    resp = mock_request("POST", "/users")
    assert resp["status_code"] == 201
    errors = validate_schema(resp["body"], SCHEMAS["user_schema"])
    record("POST /users — 201 created schema", len(errors) == 0, str(errors) if errors else "")

def test_task_schema_valid():
    resp = mock_request("GET", "/tasks/1")
    errors = validate_schema(resp["body"], SCHEMAS["task_schema"])
    record("GET /tasks/1 — valid task schema", len(errors) == 0, str(errors) if errors else "")

def test_broken_task_fields():
    resp = mock_request("GET", "/tasks/broken")
    errors = validate_schema(resp["body"], SCHEMAS["task_schema"])
    # Should detect: wrong id type, empty title, invalid status, empty assignee
    record("GET /tasks/broken — multiple schema violations detected", len(errors) >= 3, f"{len(errors)} errors: {errors}")

def test_status_code_200():
    resp = mock_request("GET", "/users/1")
    record("GET /users/1 — status code 200", resp["status_code"] == 200)

def test_unknown_endpoint():
    resp = mock_request("GET", "/does-not-exist")
    record("GET /unknown — returns 404", resp["status_code"] == 404)

def test_email_format_in_response():
    resp = mock_request("GET", "/users/1")
    email = resp["body"].get("email", "")
    import re
    valid = bool(re.match(r"^[\w.+-]+@[\w-]+\.[a-z]{2,}$", email))
    record("GET /users/1 — email format valid", valid, email)

def test_role_enum_in_response():
    resp = mock_request("GET", "/users/1")
    role = resp["body"].get("role")
    record("GET /users/1 — role is valid enum", role in ["admin", "user", "readonly"], f"role={role}")


# ── Report Generator ─────────────────────────────────────────────────────────

def generate_report():
    passed = sum(1 for r in results if r["status"] == "PASS")
    failed = sum(1 for r in results if r["status"] == "FAIL")
    report = {
        "timestamp": datetime.now().isoformat(),
        "total": len(results),
        "passed": passed,
        "failed": failed,
        "results": results
    }
    report_path = os.path.join(os.path.dirname(__file__), "../reports/test_report.json")
    os.makedirs(os.path.dirname(report_path), exist_ok=True)
    with open(report_path, "w") as f:
        json.dump(report, f, indent=2)
    print(f"\n{'='*50}")
    print(f"  Results: {passed} passed, {failed} failed / {len(results)} total")
    print(f"  Report saved to: reports/test_report.json")
    print(f"{'='*50}")


# ── Run All Tests ─────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("\n🔍 API Testing & Validation Framework\n" + "="*50)

    test_user_schema_valid()
    test_user_not_found_schema()
    test_bad_request_missing_field()
    test_create_user_201()
    test_task_schema_valid()
    test_broken_task_fields()
    test_status_code_200()
    test_unknown_endpoint()
    test_email_format_in_response()
    test_role_enum_in_response()

    generate_report()
