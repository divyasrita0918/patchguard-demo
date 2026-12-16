"""Unit tests for app/parser.py exposing unhandled JSONDecodeError."""

from app.parser import safe_parse_json


def test_safe_parse_json_valid():
    assert safe_parse_json('{"ok": true}') == {"ok": True}


def test_safe_parse_json_invalid_returns_empty_dict():
    assert safe_parse_json("not-valid-json") == {}
