"""Unit tests for app/cart.py exposing simple math and validation bugs."""

import pytest

from app.cart import apply_coupon, split_bill


def test_apply_coupon_percentage():
    assert apply_coupon(200.0, 10) == 180.0


def test_split_bill_even():
    assert split_bill(90.0, 3) == 30.0


def test_split_bill_zero_people_raises():
    with pytest.raises(ValueError, match="greater than zero"):
        split_bill(50.0, 0)
