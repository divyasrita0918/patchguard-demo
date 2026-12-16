"""Unit tests for app/formatter.py exposing unhandled AttributeError on None."""

from app.formatter import format_username


def test_format_username_normal():
    assert format_username("  Alice  ") == "alice"


def test_format_username_none_returns_anonymous():
    assert format_username(None) == "anonymous"
