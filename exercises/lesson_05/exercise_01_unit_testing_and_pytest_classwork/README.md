# Exercise 01 — Unit Testing & pytest (Classwork)

*Lesson 5, Day 5*

This lesson is about *reading* good pytest style as much as writing code.
Open `test_exercise.py` and look at how each test is written -- plain
`assert` statements, `pytest.raises` for exceptions, and one function per
behavior. Then implement the functions in `exercise.py` so all the tests
pass.

## 1. `add`

Write a function `add(a, b)` that returns `a + b`.

## 2. `subtract`

Write a function `subtract(a, b)` that returns `a - b`.

## 3. `divide`

Write a function `divide(a, b)` that returns `a / b`, but **raises
`ZeroDivisionError`** with the message `"Cannot divide by zero"` if
`b == 0`.

---

Edit `exercise.py` and fill in each function where you see `# TODO`. Then
run the tests to check your work.
