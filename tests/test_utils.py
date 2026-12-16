"""Unit tests for app/utils.py exposing IndexError, KeyError, and logic errors."""

from app.utils import get_first_item, get_user_role, is_valid_email


def test_get_first_item_empty():
    assert get_first_item([]) is None


def test_get_user_role_default():
    assert get_user_role({"name": "Alice"}) == "guest"


def test_is_valid_email_requires_domain_dot():
    assert is_valid_email("alice@example.com") is True
    assert is_valid_email("alice@invalid") is False
