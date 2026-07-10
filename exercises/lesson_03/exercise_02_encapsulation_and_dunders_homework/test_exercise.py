import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
sys.modules.pop("exercise", None)

import pytest

from exercise import Account, Person, Vector2, Wallet


def test_account_defaults():
    acc = Account()
    assert acc.balance == 1000
    assert acc._limit == 500


def test_account_check_pin():
    acc = Account()
    assert acc.check_pin(1234) is True
    assert acc.check_pin(9999) is False


def test_account_pin_is_name_mangled():
    acc = Account()
    assert acc._Account__pin == 1234


def test_person_age_getter():
    p = Person("Alice", 25)
    assert p.age == 25


def test_person_age_setter_valid():
    p = Person("Alice", 25)
    p.age = 26
    assert p.age == 26


def test_person_age_setter_negative_raises():
    p = Person("Alice", 25)
    with pytest.raises(ValueError):
        p.age = -1


def test_person_age_deleter():
    p = Person("Alice", 25)
    del p.age
    with pytest.raises(AttributeError):
        p.age


def test_vector2_add():
    assert Vector2(1, 2) + Vector2(3, 4) == Vector2(4, 6)


def test_vector2_sub():
    assert Vector2(5, 5) - Vector2(2, 1) == Vector2(3, 4)


def test_vector2_mul():
    assert Vector2(2, 3) * 3 == Vector2(6, 9)


def test_wallet_add_and_len():
    w = Wallet()
    w.add(10)
    w.add(20)
    assert len(w) == 2


def test_wallet_iter():
    w = Wallet()
    w.add(5)
    w.add(15)
    assert list(w) == [5, 15]
    assert sum(w) == 20
