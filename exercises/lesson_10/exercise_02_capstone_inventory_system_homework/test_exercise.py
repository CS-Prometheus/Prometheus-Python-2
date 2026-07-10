import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
sys.modules.pop("exercise", None)

import pytest

from exercise import Electronics, Food, InMemoryStorage, ListNotifier, Inventory


@pytest.fixture
def electronics():
    return Electronics("E001", "Laptop", 999.99, 10, warranty_years=2)


@pytest.fixture
def food():
    return Food("F001", "Coffee", 12.99, 50)


@pytest.fixture
def inv():
    return Inventory(InMemoryStorage(), notifier=None)


@pytest.fixture
def populated_inv(inv, electronics, food):
    inv.add_product(electronics)
    inv.add_product(food)
    return inv


def test_storage_save_and_load():
    storage = InMemoryStorage()
    storage.save([1, 2, 3])
    assert storage.load() == [1, 2, 3]


def test_storage_load_returns_copy():
    storage = InMemoryStorage()
    storage.save([1, 2, 3])
    loaded = storage.load()
    loaded.append(4)
    assert storage.load() == [1, 2, 3]


def test_notifier_alert():
    notifier = ListNotifier()
    notifier.alert("Low stock: Widget")
    assert notifier.alerts == ["Low stock: Widget"]


def test_add_product(inv, electronics):
    inv.add_product(electronics)
    assert "E001" in inv._products


def test_sell_reduces_quantity(populated_inv):
    populated_inv.sell("E001", 3)
    assert populated_inv._products["E001"].quantity == 7


def test_sell_unknown_sku_raises(inv):
    with pytest.raises(KeyError, match="SKU not found: UNKNOWN"):
        inv.sell("UNKNOWN", 1)


def test_sell_triggers_low_stock_alert():
    notifier = ListNotifier()
    inv = Inventory(InMemoryStorage(), notifier=notifier)
    inv.add_product(Electronics("E001", "Laptop", 999.99, 6))
    inv.sell("E001", 2)  # quantity -> 4, below threshold of 5
    assert len(notifier.alerts) == 1
    assert "Laptop" in notifier.alerts[0]


def test_sell_no_alert_above_threshold():
    notifier = ListNotifier()
    inv = Inventory(InMemoryStorage(), notifier=notifier)
    inv.add_product(Electronics("E001", "Laptop", 999.99, 20))
    inv.sell("E001", 2)  # quantity -> 18, still above threshold
    assert notifier.alerts == []


def test_sell_without_notifier_does_not_raise(inv, electronics):
    inv.add_product(electronics)
    inv.sell("E001", 8)  # drops below threshold, but no notifier injected
    assert inv._products["E001"].quantity == 2


def test_search(populated_inv):
    results = populated_inv.search("laptop")
    assert len(results) == 1
    assert results[0].sku == "E001"


def test_filter_by_type(populated_inv):
    results = populated_inv.filter_by_type(Food)
    assert len(results) == 1
    assert results[0].sku == "F001"


def test_low_stock(inv):
    e = Electronics("X", "Test", 10, 3)  # qty=3 < threshold
    inv.add_product(e)
    assert len(inv.low_stock()) == 1


def test_sorted_by_name(populated_inv):
    names = [p.name for p in populated_inv.sorted_by("name")]
    assert names == sorted(names)


def test_sorted_by_price_reverse(populated_inv):
    prices = [p.price for p in populated_inv.sorted_by("price", reverse=True)]
    assert prices == sorted(prices, reverse=True)


def test_sorted_by_unknown_key_falls_back_to_name(populated_inv):
    assert populated_inv.sorted_by("bogus") == populated_inv.sorted_by("name")
