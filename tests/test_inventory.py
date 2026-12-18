"""Unit tests for app/inventory.py exposing simple stock boundary bugs."""

import pytest

from app.inventory import is_in_stock, restock_item


def test_is_in_stock_positive():
    assert is_in_stock(3) is True


def test_is_in_stock_zero():
    assert is_in_stock(0) is False


def test_restock_item_valid():
    assert restock_item(5, 4) == 9


def test_restock_item_non_positive_raises():
    with pytest.raises(ValueError):
        restock_item(5, 0)
