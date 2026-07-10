# Exercise 02 — Classes & Objects (Homework)

*Lesson 1, Day 1*

Write your answers as Python code by filling in the classes in
`exercise.py`. Test each one by running the tests; the last one is the
most involved.

## 1. `BankAccount`

Define a class called `BankAccount` with:

- `__init__(self, owner, balance=0)` storing `owner` and `balance`
- `deposit(self, amount)` that adds `amount` to `balance` and returns the
  new balance
- `withdraw(self, amount)` that subtracts `amount` from `balance` and
  returns the new balance, but **raises `ValueError`** with the message
  `"Insufficient funds"` if `amount > balance` (don't change the balance
  in that case)
- `__str__(self)` returning `f"{self.owner}'s account: ${self.balance:.2f}"`

## 2. `Playlist` — Avoiding the Mutable Default Trap

Define a class called `Playlist` with:

- `__init__(self, name)` storing `name`, and creating a **new, empty
  list** for `songs` on `self` (not a shared class-level list!)
- `add_song(self, song)` that appends `song` to `self.songs`

Two different `Playlist` instances must never share the same underlying
list — adding a song to one playlist must not affect another.

## 3. `Book` — A Developer-Friendly `__repr__`

Define a class called `Book` with:

- `__init__(self, title, author)` storing both
- `__repr__(self)` returning `f"Book(title={self.title!r}, author={self.author!r})"`
  — a representation that looks like the code you'd type to recreate the
  object

## 4. Identity vs Equality

Write a function called `compare_identity(a, b)` that takes two values and
returns a tuple `(equal, same_object)` where `equal` is the result of
`a == b` and `same_object` is the result of `a is b`.

```python
x = [1, 2, 3]
y = [1, 2, 3]
compare_identity(x, y)  # (True, False)  -- equal values, different objects
compare_identity(x, x)  # (True, True)   -- same object
```

---

Edit `exercise.py` and fill in each class/function where you see `# TODO`.
Then run the tests to check your work.
