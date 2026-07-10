import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
sys.modules.pop("exercise", None)

import types

from exercise import even_squares, word_lengths, unique_lengths, flatten, primes


def test_even_squares():
    assert even_squares([1, 2, 3, 4, 5, 6]) == [4, 16, 36]


def test_even_squares_no_evens():
    assert even_squares([1, 3, 5]) == []


def test_word_lengths():
    assert word_lengths(["hi", "hello", "hey"]) == {"hi": 2, "hello": 5, "hey": 3}


def test_unique_lengths():
    assert unique_lengths(["hi", "hello", "hey"]) == {2, 3, 5}


def test_flatten():
    assert flatten([[1, 2, 3], [4, 5, 6]]) == [1, 2, 3, 4, 5, 6]


def test_flatten_ragged():
    assert flatten([[1], [2, 3], []]) == [1, 2, 3]


def test_primes_is_generator():
    gen = primes(10)
    assert isinstance(gen, types.GeneratorType)


def test_primes_values():
    assert list(primes(20)) == [2, 3, 5, 7, 11, 13, 17, 19]


def test_primes_small_limit():
    assert list(primes(2)) == []
