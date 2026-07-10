import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
sys.modules.pop("exercise", None)

import math
import pytest

from exercise import (
    Shape,
    Circle,
    Square,
    Vehicle,
    Car,
    Truck,
    total_area,
    is_a,
    is_subclass,
)


def test_shape_default_area():
    assert Shape().area() == 0


def test_circle_area():
    c = Circle(5)
    assert c.area() == pytest.approx(math.pi * 25)


def test_square_area():
    s = Square(4)
    assert s.area() == 16


def test_car_extends_start():
    c = Car()
    assert c.start() == "Engine started, seatbelt reminder!"


def test_truck_replaces_start():
    t = Truck()
    assert t.start() == "Diesel truck cranking up..."


def test_vehicle_start_unchanged():
    v = Vehicle()
    assert v.start() == "Engine started"


def test_total_area():
    shapes = [Circle(5), Square(3), Square(2)]
    expected = math.pi * 25 + 9 + 4
    assert total_area(shapes) == pytest.approx(expected)


def test_total_area_empty():
    assert total_area([]) == 0


def test_is_a():
    assert is_a(Circle(1), Shape) is True
    assert is_a(Circle(1), Square) is False


def test_is_subclass():
    assert is_subclass(Circle, Shape) is True
    assert is_subclass(Car, Vehicle) is True
    assert is_subclass(Truck, Car) is False
