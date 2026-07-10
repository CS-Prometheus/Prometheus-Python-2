import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
sys.modules.pop("exercise", None)

from exercise import Dog, Counter, Point


def test_dog_species_is_class_variable():
    assert Dog.species == "Canis lupus familiaris"


def test_dog_instance_attributes():
    rex = Dog("Rex", "Labrador", 3)
    assert rex.name == "Rex"
    assert rex.breed == "Labrador"
    assert rex.age == 3
    assert rex.species == "Canis lupus familiaris"


def test_dog_bark():
    rex = Dog("Rex", "Labrador", 3)
    assert rex.bark() == "Rex says: Woof!"

    luna = Dog("Luna", "Husky", 5)
    assert luna.bark() == "Luna says: Woof!"


def test_counter_starts_at_zero():
    c = Counter()
    assert c.value() == 0


def test_counter_increment():
    c = Counter()
    c.increment()
    c.increment()
    assert c.value() == 2


def test_counter_instances_are_independent():
    a = Counter()
    b = Counter()
    a.increment()
    a.increment()
    b.increment()
    assert a.value() == 2
    assert b.value() == 1


def test_point_str():
    p = Point(3, 4)
    assert str(p) == "Point(3, 4)"


def test_point_str_negative_values():
    p = Point(-1, 0)
    assert str(p) == "Point(-1, 0)"
