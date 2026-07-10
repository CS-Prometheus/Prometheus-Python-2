# Exercise 02 — Unit Testing & pytest (Homework)

*Lesson 5, Day 5*

This time, `test_exercise.py` also demonstrates **fixtures** (`@pytest.fixture`)
for shared test data. Read through it to see how a fixture gets injected
into a test just by naming it as a parameter. Then implement the
functions in `exercise.py` so every test passes.

## 1. `is_palindrome`

Write a function `is_palindrome(s)` that returns `True` if `s` reads the
same forwards and backwards, **ignoring case and spaces**. For example,
`"Never Odd or Even"` is a palindrome once you ignore case and spaces.

## 2. `word_count`

Write a function `word_count(s)` that returns a dictionary mapping each
lowercase word in `s` to how many times it appears. Split on whitespace,
and strip basic punctuation (`.`, `,`, `!`, `?`) from each word before
counting.

```python
word_count("The cat sat. The cat ran!")
# {"the": 2, "cat": 2, "sat": 1, "ran": 1}
```

## 3. `most_common_word`

Write a function `most_common_word(s)` that returns the single most
frequent word from `word_count(s)`. If there's a tie, return whichever
word appears **first** in the original string.

---

Edit `exercise.py` and fill in each function where you see `# TODO`. Then
run the tests to check your work.
