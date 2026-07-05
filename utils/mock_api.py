"""
Mock API responses simulating a real REST API.
Used by the test framework to validate endpoints.
"""

MOCK_RESPONSES = {
    "GET /users/1": {
        "status_code": 200,
        "body": {"id": 1, "name": "Alice", "email": "alice@example.com", "role": "admin"}
    },
    "GET /users/999": {
        "status_code": 404,
        "body": {"error": "NOT_FOUND", "message": "User 999 not found", "code": 404}
    },
    "GET /users/invalid": {
        "status_code": 400,
        "body": {"error": "BAD_REQUEST", "message": "Invalid user ID"}
        # Missing 'code' field — intentional for edge-case testing
    },
    "POST /users": {
        "status_code": 201,
        "body": {"id": 2, "name": "Bob", "email": "bob@example.com", "role": "user"}
    },
    "POST /users/bad": {
        "status_code": 422,
        "body": {"error": "VALIDATION_ERROR", "message": "Email is invalid", "code": 422}
    },
    "GET /tasks/1": {
        "status_code": 200,
        "body": {"id": 1, "title": "Set up CI", "status": "completed", "assignee": "alice", "priority": "high"}
    },
    "GET /tasks/broken": {
        "status_code": 200,
        "body": {"id": "not-an-int", "title": "", "status": "unknown", "assignee": ""}
        # Intentionally malformed — for failure pattern detection
    },
}


def mock_request(method: str, endpoint: str) -> dict:
    key = f"{method.upper()} {endpoint}"
    return MOCK_RESPONSES.get(key, {
        "status_code": 404,
        "body": {"error": "NOT_FOUND", "message": f"Endpoint '{endpoint}' not found", "code": 404}
    })
