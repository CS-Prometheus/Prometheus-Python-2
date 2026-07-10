import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
sys.modules.pop("exercise", None)

import pytest

from exercise import add, subtract, divide


def test_add_positive():
    assert add(3, 4) == 7


def test_add_negative():
    assert add(-1, -1) == -2


def test_add_zero():
    assert add(0, 5) == 5


def test_subtract():
    assert subtract(10, 3) == 7


def test_divide_normal():
    assert divide(10, 2) == 5.0


def test_divide_by_zero():
    # pytest.raises checks that the block raises the right exception
    # AND lets you inspect the message with match=.
    with pytest.raises(ZeroDivisionError, match="Cannot divide by zero"):
        divide(10, 0)


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (1, 1, 2),
        (2, 3, 5),
        (-5, 5, 0),
        (100, 200, 300),
    ],
)
def test_add_parametrized(a, b, expected):
    """One test definition, run four times with different inputs."""
    assert add(a, b) == expected
