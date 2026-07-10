# Exercise 01 — Inheritance & Polymorphism (Classwork)

*Lesson 2, Day 2*

Write your answers as Python code by filling in the classes in
`exercise.py`. Test each one by running the tests.

## 1. `Animal`, `Dog`, `Cat`

Define a base class `Animal` with:

- `__init__(self, name, sound)` storing both
- `speak(self)` returning `f"{self.name} says {self.sound}!"`

Define `Dog(Animal)` with an extra method `fetch(self, item)` returning
`f"{self.name} fetched the {item}!"`.

Define `Cat(Animal)` with an extra method `purr(self)` returning
`f"{self.name} purrs..."`.

Both `Dog` and `Cat` should inherit `speak()` from `Animal` without
redefining it.

## 2. `GuideDog` — Three-Level Inheritance with `super()`

Define `Animal` (as above, but this time give it just `__init__(self,
name)` storing `name`).

Define `Dog(Animal)` with `__init__(self, name, breed)` that calls
`super().__init__(name)` and then stores `breed`.

Define `GuideDog(Dog)` with `__init__(self, name, breed, owner)` that
calls `super().__init__(name, breed)` and then stores `owner`.

A `GuideDog` instance should end up with all three attributes: `name`,
`breed`, and `owner`.

*(Note: this exercise defines its own, separate `Animal`/`Dog` classes
from Part 1 — see `exercise.py` for the exact names used in tests,
`Animal2`/`Dog2`/`GuideDog`.)*

---

Edit `exercise.py` and fill in each class where you see `# TODO`. Then
run the tests to check your work.
