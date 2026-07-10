import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
sys.modules.pop("exercise", None)

import pytest

from exercise import is_palindrome, word_count, most_common_word


@pytest.fixture
def sample_sentence():
    """A shared piece of test data -- pytest injects this into any test
    that names it as a parameter."""
    return "The cat sat. The cat ran! The cat slept."


def test_is_palindrome_simple():
    assert is_palindrome("racecar") is True


def test_is_palindrome_ignores_case_and_spaces():
    assert is_palindrome("Never Odd or Even") is True


def test_is_palindrome_false():
    assert is_palindrome("hello") is False


@pytest.mark.parametrize(
    "text, expected",
    [
        ("racecar", True),
        ("A man a plan a canal Panama", True),
        ("not a palindrome", False),
        ("", True),
    ],
)
def test_is_palindrome_parametrized(text, expected):
    assert is_palindrome(text) is expected


def test_word_count_basic():
    assert word_count("The cat sat. The cat ran!") == {
        "the": 2,
        "cat": 2,
        "sat": 1,
        "ran": 1,
    }


def test_word_count_with_fixture(sample_sentence):
    counts = word_count(sample_sentence)
    assert counts["the"] == 3
    assert counts["cat"] == 3


def test_most_common_word(sample_sentence):
    assert most_common_word(sample_sentence) in ("the", "cat")


def test_most_common_word_tiebreak_uses_first_occurrence():
    # "the" appears before "cat", and both occur twice -> "the" wins
    assert most_common_word("the cat, the cat") == "the"
