# Exercise 01 — Advanced OOP (Classwork)

*Lesson 9, Day 9*

Write your answers as Python code by filling in the classes in
`exercise.py`. Test each one by running the tests.

## 1. Multiple Inheritance & MRO

Define:

```python
class A:
    def hello(self): return "A"

class B(A):
    def hello(self): return "B→" + super().hello()

class C(A):
    def hello(self): return "C→" + super().hello()

class D(B, C):
    def hello(self): return "D→" + super().hello()
```

(These are already provided in `exercise.py` -- nothing to fill in for
them.) Write a function `get_mro_names(cls)` that returns a list of class
**names** (strings) from `cls.__mro__`, in order.

```python
get_mro_names(D)  # ["D", "B", "C", "A", "object"]
```

## 2. Mixins — `LogMixin`, `JSONMixin`, `User`

Define a class `LogMixin` with a method `log(self, msg)` that appends
`f"[{type(self).__name__}] {msg}"` to `self.logs` (a list -- see `User`
below, which creates it in `__init__`).

Define a class `JSONMixin` with a method `to_dict(self)` that returns a
copy of `self.__dict__` **excluding** the `"logs"` key (so serializing a
user doesn't dump its log history), and a method `to_json(self)` that
returns `json.dumps(self.to_dict())`.

Define a class `User(LogMixin, JSONMixin)` with `__init__(self, name,
email)` storing `name`, `email`, and a new empty list `self.logs`, and a
method `register(self)` that calls `self.log(f"New user: {self.name}")`
(from `LogMixin`) and then returns `self.to_json()` (from `JSONMixin`).

---

Edit `exercise.py` and fill in each class/function where you see
`# TODO`. Then run the tests to check your work.
