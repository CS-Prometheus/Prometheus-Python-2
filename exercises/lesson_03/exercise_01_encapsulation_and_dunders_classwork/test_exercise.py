import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
sys.modules.pop("exercise", None)

import pytest

from exercise import Temperature, Vector


def test_temperature_default():
    t = Temperature()
    assert t.celsius == 0


def test_temperature_getter():
    t = Temperature(25)
    assert t.celsius == 25


def test_temperature_setter_valid():
    t = Temperature()
    t.celsius = 100
    assert t.celsius == 100


def test_temperature_setter_type_error():
    t = Temperature()
    with pytest.raises(TypeError):
        t.celsius = "hot"


def test_temperature_setter_below_absolute_zero():
    t = Temperature()
    with pytest.raises(ValueError):
        t.celsius = -300


def test_temperature_fahrenheit():
    t = Temperature(0)
    assert t.fahrenheit == 32
    t.celsius = 100
    assert t.fahrenheit == 212


def test_vector_magnitude():
    v = Vector(3, 4)
    assert v.magnitude() == 5


def test_vector_eq():
    assert Vector(3, 4) == Vector(3, 4)
    assert not (Vector(3, 4) == Vector(1, 1))


def test_vector_lt():
    v1 = Vector(3, 4)  # magnitude 5
    v2 = Vector(1, 0)  # magnitude 1
    assert v2 < v1
    assert not (v1 < v2)


def test_vector_sorted():
    v1 = Vector(3, 4)  # magnitude 5
    v2 = Vector(1, 0)  # magnitude 1
    assert sorted([v1, v2]) == [v2, v1]
