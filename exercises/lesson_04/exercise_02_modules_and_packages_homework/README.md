# Exercise 02 — Modules & Packages (Homework)

*Lesson 4, Day 4*

Write your answers as Python code by filling in the functions in
`exercise.py`. Test each one by running the tests.

## 1. `parse_requirements`

Write a function `parse_requirements(text)` that parses `requirements.txt`
-style content (one `package==version` per line, blank lines ignored)
into a list of `(package, version)` tuples, in the order they appear.

```python
parse_requirements("requests==2.31.0\n\nnumpy==1.26.0\n")
# [("requests", "2.31.0"), ("numpy", "1.26.0")]
```

## 2. `pin_versions`

Write a function `pin_versions(packages)` that takes a dict like
`{"requests": "2.31.0", "numpy": "1.26.0"}` and returns a
`requirements.txt`-style string: one `package==version` line per entry,
each ending in `\n`, in the **same order the dict was given** (Python
dicts preserve insertion order).

## 3. `resolve_import_style`

Write a function `resolve_import_style(code)` that takes a short code
string and returns a human-readable description:

| `code`                | returns                                    |
|------------------------|---------------------------------------------|
| `"import module"`       | `"full module import"`                       |
| `"from module import X"`| `"direct import of a specific name"`         |
| `"import module as m"`  | `"aliased import"`                           |
| `"from . import X"`     | `"relative import from the same package"`    |

Any other input should return `"unknown import style"`.

## 4. `add_to_search_path`

Write a function `add_to_search_path(paths, new_path)` that takes a list
representing `sys.path` and a new path to add. It should insert
`new_path` at **index 0** (so it's checked first) *only if it isn't
already in the list*, and return the resulting list. The original list
passed in should not be mutated -- return a new list.

---

Edit `exercise.py` and fill in each function where you see `# TODO`. Then
run the tests to check your work.
