import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
sys.modules.pop("exercise", None)

import pytest

from exercise import Student, save_all, PluginBase, PDFPlugin, CSVPlugin


def test_student_fields():
    s = Student("Alice", 3.9)
    assert s.name == "Alice"
    assert s.gpa == 3.9
    assert s.courses == []


def test_student_add_course():
    s = Student("Alice", 3.9)
    s.add_course("CS101")
    assert s.courses == ["CS101"]


def test_student_courses_not_shared_between_instances():
    s1 = Student("Alice", 3.9)
    s2 = Student("Bob", 3.0)
    s1.add_course("CS101")
    assert s2.courses == []


def test_student_is_honor_roll():
    assert Student("Alice", 3.9).is_honor_roll() is True
    assert Student("Bob", 3.0).is_honor_roll() is False


def test_student_equality():
    assert Student("Alice", 3.9) == Student("Alice", 3.9)


def test_student_ordering():
    low = Student("Aaron", 2.0)
    high = Student("Aaron", 4.0)
    assert low < high
    assert sorted([high, low]) == [low, high]


class Product:
    """Doesn't inherit Serializable, but has the right method -- duck typing."""

    def __init__(self, title, price):
        self.title = title
        self.price = price

    def to_dict(self):
        return {"title": self.title, "price": self.price}


def test_save_all():
    items = [Product("Widget", 9.99), Product("Gadget", 19.99)]
    assert save_all(items) == [
        {"title": "Widget", "price": 9.99},
        {"title": "Gadget", "price": 19.99},
    ]


def test_save_all_empty():
    assert save_all([]) == []


def test_plugin_auto_registration():
    assert PluginBase.get_plugin("pdf") is PDFPlugin
    assert PluginBase.get_plugin("csv") is CSVPlugin


def test_plugin_unknown_returns_none():
    assert PluginBase.get_plugin("does-not-exist") is None


def test_plugin_process():
    assert PDFPlugin().process() == "Processing PDF"
    assert CSVPlugin().process() == "Processing CSV"
