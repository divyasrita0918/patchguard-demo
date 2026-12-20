"""JSON parsing helper with an intentional error-handling bug."""

import json
from typing import Any, Dict


def safe_parse_json(raw: str) -> Dict[str, Any]:
    """Parse a JSON object string, returning {} if invalid or empty."""
    if not raw or not raw.strip():
        return {}
    try:
        return json.loads(raw)
    except (json.JSONDecodeError, TypeError):
        return {}
