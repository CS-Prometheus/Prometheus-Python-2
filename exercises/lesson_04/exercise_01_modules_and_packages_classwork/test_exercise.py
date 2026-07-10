import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
sys.modules.pop("exercise", None)

import os

import exercise
from exercise import add, multiply, is_prime, get_public_names, build_module_path


def test_all_list_contents():
    assert sorted(exercise.__all__) == ["add", "is_prime", "multiply"]


def test_helper_not_in_all():
    assert "_helper" not in exercise.__all__


def test_add():
    assert add(2, 3) == 5


def test_multiply():
    assert multiply(4, 5) == 20


def test_is_prime_true_cases():
    for n in [2, 3, 5, 7, 11, 13]:
        assert is_prime(n) is True


def test_is_prime_false_cases():
    for n in [0, 1, 4, 6, 8, 9, 15]:
        assert is_prime(n) is False


def test_get_public_names():
    assert get_public_names(["multiply", "add", "is_prime"]) == [
        "add",
        "is_prime",
        "multiply",
    ]


def test_build_module_path():
    assert build_module_path("my_package", "utils", "helpers.py") == os.path.join(
        "my_package", "utils", "helpers.py"
    )
