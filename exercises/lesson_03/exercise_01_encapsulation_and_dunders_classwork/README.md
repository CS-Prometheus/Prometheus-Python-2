# Exercise 01 — Encapsulation & Dunders (Classwork)

*Lesson 3, Day 3*

Write your answers as Python code by filling in the classes in
`exercise.py`. Test each one by running the tests.

## 1. `Temperature` — Validated `@property`

Define a class `Temperature` with:

- `__init__(self, celsius=0)` that sets `self.celsius = celsius` (going
  through the setter below)
- a `celsius` property with a **getter** that returns the stored value,
  and a **setter** that:
  - raises `TypeError` if the value isn't an `int` or `float`
  - raises `ValueError` if the value is below `-273.15` (absolute zero)
  - otherwise stores it
- a **read-only** `fahrenheit` property (getter only) that computes
  `self.celsius * 9 / 5 + 32`

## 2. `Vector` — Comparison Dunders

Define a class `Vector` with:

- `__init__(self, x, y)` storing both
- `magnitude(self)` returning `(self.x ** 2 + self.y ** 2) ** 0.5`
- `__eq__(self, other)` returning `True` if both `x` and `y` match
- `__lt__(self, other)` returning `True` if `self.magnitude() <
  other.magnitude()` (this also makes `Vector`s sortable with `sorted()`)

---

Edit `exercise.py` and fill in each class where you see `# TODO`. Then
run the tests to check your work.
