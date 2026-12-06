import pytest

from app.billing import LineItem, apply_discount, calculate_order_total, calculate_subtotal, split_amount


def test_subtotal_multiple_items():
    items = [LineItem("widget", 12.50, 2), LineItem("cable", 5.00, 1)]
    assert calculate_subtotal(items) == 30.0


def test_subtotal_rejects_negative_price():
    with pytest.raises(ValueError):
        calculate_subtotal([LineItem("bad", -1.0, 1)])


def test_apply_discount():
    assert apply_discount(100.0, 15.0) == 85.0


def test_split_amount_fractional():
    assert split_amount(5.0, 2) == 2.5


def test_calculate_order_total():
    items = [LineItem("plan", 50.0, 2)]
    assert calculate_order_total(items, discount_percent=10.0, tax_rate=0.1) == 99.0
