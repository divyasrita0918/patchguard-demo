"""Unit tests for app/greeting.py exposing simple capitalization bug."""

from app.greeting import format_greeting


def test_format_greeting_name():
    assert format_greeting("alice") == "Hello, Alice!"


def test_format_greeting_blank():
    assert format_greeting("   ") == "Hello, Guest!"
