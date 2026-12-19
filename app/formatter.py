"""Text formatting helper with an intentional None-handling bug."""

from typing import Optional


def format_username(name: Optional[str]) -> str:
    """Normalize a username, returning 'anonymous' when name is None or blank."""
    if name is None or not name.strip():
        return "anonymous"
    return name.strip().lower()
