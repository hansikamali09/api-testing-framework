"""
Schema validation utilities for API response testing.
Validates JSON objects against defined schemas without external dependencies.
"""

import re
from typing import Any


def validate_schema(data: Any, schema: dict, path: str = "root") -> list:
    """
    Recursively validate a data object against a schema.
    Returns a list of validation error messages.
    """
    errors = []

    # Type check
    if "type" in schema:
        expected = schema["type"]
        actual = type(data).__name__
        type_map = {"object": dict, "array": list, "string": str, "integer": int, "number": (int, float), "boolean": bool}
        expected_type = type_map.get(expected)
        if expected_type and not isinstance(data, expected_type):
            errors.append(f"[{path}] Expected type '{expected}', got '{actual}'.")
            return errors  # No point going deeper

    # Required fields
    if "required" in schema and isinstance(data, dict):
        for field in schema["required"]:
            if field not in data:
                errors.append(f"[{path}] Missing required field: '{field}'.")

    # Properties
    if "properties" in schema and isinstance(data, dict):
        for key, sub_schema in schema["properties"].items():
            if key in data:
                errors.extend(validate_schema(data[key], sub_schema, path=f"{path}.{key}"))

    # String constraints
    if isinstance(data, str):
        if "minLength" in schema and len(data) < schema["minLength"]:
            errors.append(f"[{path}] String too short (min {schema['minLength']}).")
        if "pattern" in schema and not re.match(schema["pattern"], data):
            errors.append(f"[{path}] String '{data}' does not match pattern '{schema['pattern']}'.")
        if "enum" in schema and data not in schema["enum"]:
            errors.append(f"[{path}] Value '{data}' not in allowed values {schema['enum']}.")

    # Integer/number constraints
    if isinstance(data, (int, float)):
        if "enum" in schema and data not in schema["enum"]:
            errors.append(f"[{path}] Value {data} not in allowed values {schema['enum']}.")

    return errors


def is_valid(data: Any, schema: dict) -> bool:
    return len(validate_schema(data, schema)) == 0
