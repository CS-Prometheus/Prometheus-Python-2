import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
sys.modules.pop("exercise", None)

import pytest

from exercise import Product, Electronics, Food, Clothing


def test_product_is_abstract():
    with pytest.raises(TypeError):
        Product("X", "Test", 10)


def test_electronics_basic_attributes():
    e = Electronics("E001", "Laptop", 999.99, 10)
    assert e.sku == "E001"
    assert e.name == "Laptop"
    assert e.price == 999.99
    assert e.quantity == 10
    assert e.warranty_years == 1


def test_price_rounds_to_two_decimals():
    e = Electronics("E001", "Laptop", 999.999, 10)
    assert e.price == 1000.0


def test_price_negative_raises():
    with pytest.raises(ValueError, match="negative"):
        Electronics("E001", "Bad", -100)


def test_quantity_negative_raises():
    with pytest.raises(ValueError):
        e = Electronics("E001", "Laptop", 100)
        e.quantity = -5


def test_total_value():
    e = Electronics("E001", "Laptop", 100, quantity=5)
    assert e.total_value == pytest.approx(500.0)


def test_electronics_tax_rate():
    e = Electronics("E001", "Laptop", 100)
    assert e.category_tax() == 0.10


def test_food_tax_rate_and_expiry():
    f = Food("F001", "Coffee", 12.99, 50, expiry="2027-01-01")
    assert f.category_tax() == 0.0
    assert f.expiry == "2027-01-01"


def test_clothing_tax_rate_and_default_sizes():
    c = Clothing("C001", "T-Shirt", 15.0, 20)
    assert c.category_tax() == 0.05
    assert c.sizes == ["S", "M", "L", "XL"]


def test_clothing_custom_sizes():
    c = Clothing("C001", "Shoes", 40.0, 5, sizes=["8", "9", "10"])
    assert c.sizes == ["8", "9", "10"]


def test_products_sort_by_name():
    a = Electronics("E001", "Alpha Laptop", 100)
    b = Food("F001", "Bread", 3.0)
    assert a < b
    assert sorted([b, a]) == [a, b]


def test_repr():
    e = Electronics("E001", "Laptop", 100)
    assert repr(e) == "Electronics('E001')"
