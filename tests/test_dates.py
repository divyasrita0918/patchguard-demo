"""Unit tests for app/dates.py exposing simple leap-year and boundary bugs."""

from app.dates import due_status, is_leap_year


def test_is_leap_year_2024():
    assert is_leap_year(2024) is True


def test_is_leap_year_2000():
    assert is_leap_year(2000) is True


def test_due_status_today():
    assert due_status(0) == "due today"


def test_due_status_upcoming():
    assert due_status(3) == "upcoming"
