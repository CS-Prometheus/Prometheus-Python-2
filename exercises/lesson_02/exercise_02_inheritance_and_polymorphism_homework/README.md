# Exercise 02 — Inheritance & Polymorphism (Homework)

*Lesson 2, Day 2*

Write your answers as Python code by filling in the classes/functions in
`exercise.py`. Test each one by running the tests.

## 1. `Shape`, `Circle`, `Square` — Method Overriding

Define a base class `Shape` with a method `area(self)` that returns `0`
(a default meant to be overridden).

Define `Circle(Shape)` with `__init__(self, radius)` storing `radius`,
and override `area(self)` to return `math.pi * self.radius ** 2`.

Define `Square(Shape)` with `__init__(self, side)` storing `side`, and
override `area(self)` to return `self.side ** 2`.

## 2. `Vehicle`, `Car`, `Truck` — Extending vs Replacing

Define `Vehicle` with a method `start(self)` returning `"Engine started"`.

Define `Car(Vehicle)` that **extends** the parent behavior: `start(self)`
calls `super().start()` and appends `", seatbelt reminder!"` to the
result.

Define `Truck(Vehicle)` that **replaces** the parent behavior entirely:
`start(self)` returns `"Diesel truck cranking up..."` (no call to
`super()`).

## 3. Polymorphic `total_area`

Write a function `total_area(shapes)` that takes a list of `Shape`
instances (any mix of `Circle`/`Square`) and returns the sum of calling
`.area()` on each one.

## 4. `isinstance` / `issubclass` Helper

Write a function `is_a(obj, cls)` that returns `isinstance(obj, cls)`,
and a function `is_subclass(child, parent)` that returns
`issubclass(child, parent)`.

---

Edit `exercise.py` and fill in each class/function where you see `# TODO`.
Then run the tests to check your work.
