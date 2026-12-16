"""Unit tests for app.py."""

import importlib.util
from pathlib import Path

import pytest

_APP_PATH = Path(__file__).resolve().parents[1] / "app.py"
_SPEC = importlib.util.spec_from_file_location("root_app", _APP_PATH)
_ROOT_APP = importlib.util.module_from_spec(_SPEC)
assert _SPEC and _SPEC.loader
_SPEC.loader.exec_module(_ROOT_APP)

divide = _ROOT_APP.divide


def test_divide_valid():
    assert divide(10, 2) == 5


def test_divide_by_zero_raises_value_error():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(10, 0)
