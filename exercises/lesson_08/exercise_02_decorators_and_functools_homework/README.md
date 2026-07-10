# Exercise 02 — Decorators & functools (Homework)

*Lesson 8, Day 8*

Write your answers as Python code by filling in the functions in
`exercise.py`. Test each one by running the tests.

## 1. `log_calls` — A Logging Decorator

Write a decorator `log_calls(func)` that wraps `func` so that calling the
wrapped function:

1. appends `f"call:{func.__name__}"` to a module-level list `CALL_LOG`
   *before* calling `func`
2. calls `func(*args, **kwargs)` and returns its result
3. uses `functools.wraps(func)` so the wrapped function keeps the
   original's `__name__` and `__doc__`

## 2. `memoize` — A Caching Decorator

Write a decorator `memoize(func)` that caches results in a dict keyed by
the (hashable) positional arguments tuple, so repeated calls with the
same arguments only call `func` once. Use `functools.wraps`.

## 3. `flatten_gen` — `yield from`

Write a generator function `flatten_gen(nested)` that flattens an
arbitrarily nested list using `yield from` for recursion.

```python
list(flatten_gen([1, [2, 3, [4, 5]], 6, [7, [8]]]))
# [1, 2, 3, 4, 5, 6, 7, 8]
```

## 4. `fibonacci`

Write an **infinite generator** `fibonacci()` that yields the Fibonacci
sequence forever (`0, 1, 1, 2, 3, 5, 8, ...`). Use `itertools.islice` in
your own code (not required, just useful) to test it -- the test file
already does this for you.

---

Edit `exercise.py` and fill in each function where you see `# TODO`. Then
run the tests to check your work.
