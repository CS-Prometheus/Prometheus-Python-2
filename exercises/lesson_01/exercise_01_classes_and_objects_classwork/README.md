# Exercise 01 — Classes & Objects (Classwork)

*Lesson 1, Day 1*

Write your answers as Python code by filling in the classes in
`exercise.py`. Test each one by running the tests.

## 1. The `Dog` Class

Define a class called `Dog` with:

- a **class variable** `species` set to `"Canis lupus familiaris"` (shared
  by every `Dog`)
- an `__init__(self, name, breed, age)` that stores `name`, `breed`, and
  `age` as **instance** attributes
- a method `bark(self)` that returns `f"{self.name} says: Woof!"`

```python
rex = Dog("Rex", "Labrador", 3)
rex.bark()      # "Rex says: Woof!"
rex.species     # "Canis lupus familiaris"
Dog.species     # "Canis lupus familiaris" (accessible via the class too)
```

## 2. The `Counter` Class

Define a class called `Counter` with:

- an `__init__(self)` that sets an instance attribute `count` to `0`
- a method `increment(self)` that adds `1` to `count`
- a method `value(self)` that returns the current `count`

Two separate `Counter` instances must track their counts independently —
incrementing one must **not** affect the other.

## 3. The `Point` Class

Define a class called `Point` with:

- an `__init__(self, x, y)` that stores `x` and `y`
- a `__str__(self)` that returns `f"Point({self.x}, {self.y})"` so that
  `print(Point(3, 4))` shows `Point(3, 4)`

---

Edit `exercise.py` and fill in each class where you see `# TODO`. Then
run the tests to check your work.
