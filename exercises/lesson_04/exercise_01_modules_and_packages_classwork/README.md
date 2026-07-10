# Exercise 01 — Modules & Packages (Classwork)

*Lesson 4, Day 4*

Write your answers as Python code by filling in the functions in
`exercise.py`. Test each one by running the tests.

## 1. `__all__` — Controlling `from module import *`

At the top of `exercise.py`, there is a module-level list called
`__all__`. Set it to `["add", "multiply", "is_prime"]` so only those three
names would be exported by `from exercise import *` (the helper function
`_helper` and anything else stays private).

Then implement:

- `add(a, b)` returning `a + b`
- `multiply(a, b)` returning `a * b`
- `is_prime(n)` returning `True` if `n` is a prime number (`n < 2` is
  never prime)

## 2. `get_public_names`

Write a function `get_public_names(all_list)` that takes a list of
strings (like a module's `__all__`) and returns it sorted alphabetically.
This simulates checking what a module exposes.

## 3. `build_module_path`

Write a function `build_module_path(*parts)` that joins path segments
using `os.path.join` and returns the result. For example
`build_module_path("my_package", "utils", "helpers.py")` should behave
the same as `os.path.join("my_package", "utils", "helpers.py")`.

---

Edit `exercise.py` and fill in each function where you see `# TODO`. Then
run the tests to check your work.
