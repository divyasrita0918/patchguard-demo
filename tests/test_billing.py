"""Unit tests for app/billing.py exposing TypeError on float concatenation."""

from app.billing import format_total


def test_format_total():
    assert format_total(19.5) == "Total: $19.50"
