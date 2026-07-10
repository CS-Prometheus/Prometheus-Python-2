# Exercise 01 — Capstone: Product Models (Classwork)

*Lesson 10, Day 10 — Final Project*

This is the first half of the capstone: an **Inventory Management
System**. Today you build the data models. Tomorrow's exercise (the
homework) builds the service layer on top of what you make here.

This project pulls together nearly everything from Lessons 1-9:
inheritance, ABCs, `@property` validation, dunders, and SOLID design.

## 1. `Product` — Abstract Base Class

Define an abstract base class `Product` (using `abc.ABC`) with:

- `__init__(self, sku, name, price, quantity=0)` that stores `sku` and
  `name` directly, and assigns `price` and `quantity` **through their
  property setters** (i.e. `self.price = price`, `self.quantity =
  quantity`)
- a `price` property: getter returns the stored value; setter **raises
  `ValueError`** if `price < 0` (message must contain `"negative"`),
  otherwise stores `round(float(value), 2)`
- a `quantity` property: getter returns the stored value; setter raises
  `ValueError` if `quantity < 0`, otherwise stores `int(value)`
- an abstract method `category_tax(self) -> float`
- a **read-only** property `total_value` returning `self.price *
  self.quantity`
- `__lt__(self, other)` comparing by `name` (so products can be sorted)
- `__repr__(self)` returning `f"{type(self).__name__}({self.sku!r})"`

## 2. `Electronics`, `Food`, `Clothing`

Define three subclasses of `Product`:

- `Electronics`: extra `__init__` kwarg `warranty_years=1` (stored);
  `category_tax()` returns `0.10`
- `Food`: extra `__init__` kwarg `expiry=None` (stored); `category_tax()`
  returns `0.0`
- `Clothing`: extra `__init__` kwarg `sizes=None` (stored as `sizes or
  ["S", "M", "L", "XL"]`); `category_tax()` returns `0.05`

All three should call `super().__init__(sku, name, price, quantity)`
before setting their extra attribute.

---

Edit `exercise.py` and fill in each class where you see `# TODO`. Then
run the tests to check your work.
