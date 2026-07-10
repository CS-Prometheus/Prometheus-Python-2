import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
sys.modules.pop("exercise", None)

from exercise import Animal, Dog, Cat, Animal2, Dog2, GuideDog


def test_animal_speak():
    a = Animal("Generic", "Sound")
    assert a.speak() == "Generic says Sound!"


def test_dog_inherits_speak():
    dog = Dog("Rex", "Woof")
    assert dog.speak() == "Rex says Woof!"


def test_dog_fetch():
    dog = Dog("Rex", "Woof")
    assert dog.fetch("ball") == "Rex fetched the ball!"


def test_cat_inherits_speak():
    cat = Cat("Whiskers", "Meow")
    assert cat.speak() == "Whiskers says Meow!"


def test_cat_purr():
    cat = Cat("Whiskers", "Meow")
    assert cat.purr() == "Whiskers purrs..."


def test_dog_is_instance_of_animal():
    dog = Dog("Rex", "Woof")
    assert isinstance(dog, Animal)


def test_guide_dog_three_level_chain():
    g = GuideDog("Buddy", "Labrador", "Alice")
    assert g.name == "Buddy"
    assert g.breed == "Labrador"
    assert g.owner == "Alice"


def test_guide_dog_is_instance_of_all_ancestors():
    g = GuideDog("Buddy", "Labrador", "Alice")
    assert isinstance(g, GuideDog)
    assert isinstance(g, Dog2)
    assert isinstance(g, Animal2)
