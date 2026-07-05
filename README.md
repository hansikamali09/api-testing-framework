# API Testing & Validation Framework

An automated testing framework to validate API responses, objects, and fields for schema consistency and edge-case behavior across multiple endpoints.

## Tech Stack
- **Python 3** — Test runner, schema validation, report generation
- **JSON** — Schema definitions for all API objects
- **Postman** — Manual endpoint testing (collection below)

## Features
- Schema validation for all API response objects (users, tasks, errors)
- Edge-case detection: missing fields, wrong types, invalid enums
- Failure pattern analysis across endpoints
- Reusable unit testing scripts
- Auto-generated JSON test reports

## Project Structure
```
tests/    - test_api.py       (main test runner)
schemas/  - api_schemas.json  (JSON schema definitions)
utils/    - schema_validator.py (validation logic)
          - mock_api.py         (mock API responses)
reports/  - test_report.json  (auto-generated after run)
```

## Run Tests
```bash
cd tests
python3 test_api.py
```

## Postman Collection
Import the following endpoints into Postman for manual testing:
- `GET  /users/1`         → Valid user
- `GET  /users/999`       → 404 not found
- `GET  /users/invalid`   → 400 bad request (missing field edge case)
- `POST /users`           → Create user (201)
- `GET  /tasks/1`         → Valid task
- `GET  /tasks/broken`    → Malformed response (schema violations)

## Sample Output
```
🔍 API Testing & Validation Framework
==================================================
  ✅ [PASS] GET /users/1 — valid user schema
  ✅ [PASS] GET /users/999 — 404 error schema
  ✅ [PASS] GET /users/invalid — missing field detected
  ✅ [PASS] POST /users — 201 created schema
  ✅ [PASS] GET /tasks/1 — valid task schema
  ✅ [PASS] GET /tasks/broken — multiple schema violations detected
  ...
==================================================
  Results: 10 passed, 0 failed / 10 total
```
