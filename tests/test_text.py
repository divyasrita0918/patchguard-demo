"""Unit tests for app/text.py exposing simple boundary and whitespace bugs."""

from app.text import count_words, truncate_text


def test_truncate_text_exact_length():
    assert truncate_text("hello", 5) == "hello"


def test_truncate_text_short():
    assert truncate_text("hi", 5) == "hi"


def test_count_words_normal():
    assert count_words("patch guard demo") == 3


def test_count_words_blank():
    assert count_words("   ") == 0
