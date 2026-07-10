# Exercise 01 — OOP Design Principles (Classwork)

*Lesson 7, Day 7*

Write your answers as Python code by filling in the classes in
`exercise.py`. Test each one by running the tests.

## 1. Open/Closed Principle — `Shape`, `Circle`, `Triangle`

Define an abstract base class `Shape` (using `abc.ABC`) with an abstract
method `area(self)`.

Define `Circle(Shape)` with `__init__(self, radius)` and `area(self)`
returning `math.pi * self.radius ** 2`.

Define `Triangle(Shape)` with `__init__(self, base, height)` and
`area(self)` returning `0.5 * self.base * self.height`.

Write a function `total_area(shapes)` that sums `.area()` across a list of
`Shape`s -- adding a new shape type should never require changing this
function (that's the "closed for modification" part of OCP).

## 2. Strategy Pattern — `PaymentStrategy`

Define an abstract base class `PaymentStrategy` with an abstract method
`pay(self, amount)`.

Define `CreditCard(PaymentStrategy)` with `__init__(self, card_num)` and
`pay(self, amount)` returning
`f"Charged ${amount:.2f} to card ending {self.card_num[-4:]}"`.

Define `PayPal(PaymentStrategy)` with `__init__(self, email)` and
`pay(self, amount)` returning
`f"Sent ${amount:.2f} via PayPal to {self.email}"`.

Define `ShoppingCart` with:

- `__init__(self, payment)` storing the injected `payment` strategy and a
  new empty list `self._items`
- `add(self, name, price)` appending `(name, price)` to `self._items`
- `checkout(self)` summing all item prices and calling
  `self.payment.pay(total)`, returning the result

Swapping `CreditCard` for `PayPal` should require **no changes** to
`ShoppingCart` — that's dependency injection in action.

---

Edit `exercise.py` and fill in each class/function where you see `# TODO`.
Then run the tests to check your work.
