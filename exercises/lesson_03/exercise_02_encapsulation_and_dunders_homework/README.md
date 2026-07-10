# Exercise 02 — Encapsulation & Dunders (Homework)

*Lesson 3, Day 3*

Write your answers as Python code by filling in the classes in
`exercise.py`. Test each one by running the tests; the last one is the
most involved.

## 1. `Account` — Public, Protected, Private

Define a class `Account` with:

- `__init__(self)` that sets `self.balance = 1000` (public), `self._limit
  = 500` (protected, by convention), and `self.__pin = 1234` (private,
  name-mangled)
- `check_pin(self, pin)` returning `pin == self.__pin` (accessing the
  private attribute from *inside* the class is fine)

## 2. `Person` — Property with a Deleter

Define a class `Person` with:

- `__init__(self, name, age)` storing both (store age through the
  property below)
- an `age` property: getter returns the stored value; setter raises
  `ValueError` if `value < 0`; **deleter** removes the stored attribute

## 3. `Vector2` — Arithmetic Dunders

Define a class `Vector2` with `__init__(self, x, y)` and:

- `__add__(self, other)` returning a new `Vector2(self.x + other.x, self.y + other.y)`
- `__sub__(self, other)` returning a new `Vector2(self.x - other.x, self.y - other.y)`
- `__mul__(self, scalar)` returning a new `Vector2(self.x * scalar, self.y * scalar)`
- `__eq__(self, other)` comparing `x` and `y`

## 4. `Wallet` — `__len__` and `__iter__`

Define a class `Wallet` with:

- `__init__(self)` creating a new, empty list `self._amounts`
- `add(self, amount)` appending `amount` to `self._amounts`
- `__len__(self)` returning the number of amounts stored
- `__iter__(self)` returning an iterator over `self._amounts` (so
  `for amount in wallet:` works, and so does `list(wallet)`)

---

Edit `exercise.py` and fill in each class where you see `# TODO`. Then
run the tests to check your work.
