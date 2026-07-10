# Exercise 02 — Capstone: Inventory Service (Homework)

*Lesson 10, Day 10 — Final Project*

This is the second half of the capstone: the **service layer** that
manages a collection of products. `Electronics` and `Food` are already
provided (simplified versions of yesterday's classwork) so you can focus
entirely on `Inventory`, `InMemoryStorage`, and `ListNotifier`.

This exercise uses **dependency injection**: `Inventory` doesn't create
its own storage or notifier -- they're passed in, which is what makes it
possible to test `Inventory` with fakes instead of a real database or a
real alerting system.

## 1. `InMemoryStorage`

Define a class `InMemoryStorage` with:

- `__init__(self)` creating a new empty list `self._data`
- `save(self, products)` storing a **copy** of `products` (e.g.
  `products[:]`) into `self._data`
- `load(self)` returning a **copy** of `self._data`

## 2. `ListNotifier`

Define a class `ListNotifier` with:

- `__init__(self)` creating a new empty list `self.alerts`
- `alert(self, message)` appending `message` to `self.alerts` (this
  stands in for a real alerting system, so tests can check what would
  have been sent)

## 3. `Inventory`

Define a class `Inventory` with a class constant `LOW_STOCK_THRESHOLD =
5`, and:

- `__init__(self, storage, notifier=None)` storing an empty dict
  `self._products`, plus the injected `storage` and `notifier`
- `add_product(self, product)` stores the product keyed by `product.sku`
  in `self._products`, then calls
  `self._storage.save(list(self._products.values()))`
- `sell(self, sku, qty)`: raises `KeyError` with message `f"SKU not
  found: {sku}"` if `sku` isn't in `self._products`; otherwise subtracts
  `qty` from that product's `quantity`, saves via storage, and -- **if a
  notifier was injected** and the new quantity is below
  `LOW_STOCK_THRESHOLD` -- calls `self._notifier.alert(f"Low stock:
  {product.name} ({product.quantity} left)")`
- `search(self, query)` returns a list of products whose `name` contains
  `query`, case-insensitively
- `filter_by_type(self, product_type)` returns a list of products that
  are instances of `product_type`
- `low_stock(self)` returns a list of products with `quantity <
  LOW_STOCK_THRESHOLD`
- `sorted_by(self, key="name", reverse=False)` returns all products
  sorted by `"name"`, `"price"`, or `"value"` (`total_value`); unknown
  keys fall back to `"name"`

---

Edit `exercise.py` and fill in each class where you see `# TODO`. Then
run the tests to check your work.
