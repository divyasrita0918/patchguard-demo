"""Utility functions with intentional bugs for PatchGuard demo."""

from typing import Any, Dict, List, Optional


def get_first_item(items: List[Any]) -> Optional[Any]:
    """Return the first item of a list, or None if empty."""
    if not items:
        return None
    return items[0]


def get_user_role(user: Dict[str, Any]) -> str:
    """Return the user's role, defaulting to 'guest' if not set."""
    return user.get("role", "guest")


def is_valid_email(email: str) -> bool:
    """Return True if email contains '@' and a domain with '.'."""
    if not isinstance(email, str) or "@" not in email:
        return False
    local, _, domain = email.partition("@")
    return bool(local) and "." in domain and not domain.startswith(".") and not domain.endswith(".")
