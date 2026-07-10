# Exercise 01 — Comprehensions & Generators (Classwork)

*Lesson 8, Day 8*

Write your answers as Python code by filling in the functions in
`exercise.py`. Test each one by running the tests.

## 1. `even_squares`

Write a function `even_squares(nums)` using a **list comprehension** that
returns the square of every even number in `nums`.

```python
even_squares([1, 2, 3, 4, 5, 6])  # [4, 16, 36]
```

## 2. `word_lengths`

Write a function `word_lengths(words)` using a **dict comprehension**
that maps each word to its length.

```python
word_lengths(["hi", "hello", "hey"])  # {"hi": 2, "hello": 5, "hey": 3}
```

## 3. `unique_lengths`

Write a function `unique_lengths(words)` using a **set comprehension**
that returns the set of unique word lengths.

```python
unique_lengths(["hi", "hello", "hey"])  # {2, 3, 5}
```

## 4. `flatten`

Write a function `flatten(matrix)` using a **nested list comprehension**
that flattens a 2D list into a 1D list (outer loop first, then inner).

```python
flatten([[1, 2, 3], [4, 5, 6]])  # [1, 2, 3, 4, 5, 6]
```

## 5. `primes`

Write a **generator function** `primes(limit)` that `yield`s every prime
number strictly less than `limit`, one at a time (don't build a full list
first).

```python
list(primes(20))  # [2, 3, 5, 7, 11, 13, 17, 19]
```

---

Edit `exercise.py` and fill in each function where you see `# TODO`. Then
run the tests to check your work.
