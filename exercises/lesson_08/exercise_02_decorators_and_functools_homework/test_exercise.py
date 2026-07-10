import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
sys.modules.pop("exercise", None)

from itertools import islice

import exercise
from exercise import log_calls, memoize, flatten_gen, fibonacci


def test_log_calls_appends_to_log():
    exercise.CALL_LOG.clear()

    @log_calls
    def add(a, b):
        return a + b

    result = add(2, 3)
    assert result == 5
    assert exercise.CALL_LOG == ["call:add"]


def test_log_calls_preserves_metadata():
    @log_calls
    def greet():
        """Say hello."""
        return "hello"

    assert greet.__name__ == "greet"
    assert greet.__doc__ == "Say hello."


def test_memoize_caches_result():
    calls = []

    @memoize
    def slow_square(n):
        calls.append(n)
        return n * n

    assert slow_square(5) == 25
    assert slow_square(5) == 25
    assert calls == [5]  # only called once


def test_memoize_different_args_not_cached_together():
    @memoize
    def double(n):
        return n * 2

    assert double(2) == 4
    assert double(3) == 6


def test_flatten_gen():
    nested = [1, [2, 3, [4, 5]], 6, [7, [8]]]
    assert list(flatten_gen(nested)) == [1, 2, 3, 4, 5, 6, 7, 8]


def test_flatten_gen_flat_list():
    assert list(flatten_gen([1, 2, 3])) == [1, 2, 3]


def test_fibonacci_first_values():
    assert list(islice(fibonacci(), 8)) == [0, 1, 1, 2, 3, 5, 8, 13]


def test_fibonacci_is_infinite():
    gen = fibonacci()
    first_20 = list(islice(gen, 20))
    assert len(first_20) == 20
