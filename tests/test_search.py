"""Unit tests for app/search.py exposing negative-number max bug."""

from app.search import find_max


def test_find_max_positive():
    assert find_max([1, 7, 3]) == 7


def test_find_max_all_negative():
    assert find_max([-5, -2, -9]) == -2
