import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
sys.modules.pop("exercise", None)

import pytest

from exercise import BankAccount, Playlist, Book, compare_identity


def test_bank_account_initial_balance():
    acc = BankAccount("Alice", 100)
    assert acc.owner == "Alice"
    assert acc.balance == 100


def test_bank_account_default_balance():
    acc = BankAccount("Bob")
    assert acc.balance == 0


def test_bank_account_deposit():
    acc = BankAccount("Alice", 100)
    assert acc.deposit(50) == 150
    assert acc.balance == 150


def test_bank_account_withdraw():
    acc = BankAccount("Alice", 100)
    assert acc.withdraw(40) == 60
    assert acc.balance == 60


def test_bank_account_withdraw_insufficient_funds():
    acc = BankAccount("Alice", 100)
    with pytest.raises(ValueError, match="Insufficient funds"):
        acc.withdraw(150)
    assert acc.balance == 100  # unchanged


def test_bank_account_str():
    acc = BankAccount("Alice", 100)
    assert str(acc) == "Alice's account: $100.00"


def test_playlist_add_song():
    p = Playlist("Road Trip")
    p.add_song("Song A")
    p.add_song("Song B")
    assert p.songs == ["Song A", "Song B"]


def test_playlist_instances_do_not_share_songs():
    p1 = Playlist("Workout")
    p2 = Playlist("Chill")
    p1.add_song("Pump It")
    assert p2.songs == []


def test_book_repr():
    b = Book("Dune", "Frank Herbert")
    assert repr(b) == "Book(title='Dune', author='Frank Herbert')"


def test_compare_identity_equal_but_not_same():
    a = [1, 2, 3]
    b = [1, 2, 3]
    assert compare_identity(a, b) == (True, False)


def test_compare_identity_same_object():
    a = [1, 2, 3]
    assert compare_identity(a, a) == (True, True)


def test_compare_identity_not_equal():
    assert compare_identity([1, 2], [3, 4]) == (False, False)
