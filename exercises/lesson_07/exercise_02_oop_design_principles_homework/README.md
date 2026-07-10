# Exercise 02 — OOP Design Principles (Homework)

*Lesson 7, Day 7*

Write your answers as Python code by filling in the classes in
`exercise.py`. Test each one by running the tests; the last one is the
most involved.

## 1. Factory Pattern — `ShapeFactory`

`Circle`, `Square`, and `Triangle` classes are already provided in
`exercise.py` (each just stores whatever kwargs it's given) -- don't
change them.

Define `ShapeFactory` with a `classmethod create(cls, shape_type,
**kwargs)` that looks up `shape_type` in a dict mapping `"circle"` ->
`Circle`, `"rect"` -> `Square`, `"tri"` -> `Triangle`, then constructs and
returns that class with `**kwargs`. If `shape_type` isn't recognized,
raise `ValueError(f"Unknown shape: {shape_type}")`.

## 2. Observer Pattern — `EventEmitter`

Define a class `EventEmitter` with:

- `__init__(self)` creating a new empty dict `self._handlers`
- `on(self, event, handler)` registering `handler` under `event` (an
  event can have multiple handlers -- store them in a list)
- `emit(self, event, *args, **kwargs)` calling every handler registered
  for `event`, in registration order, passing along `*args, **kwargs`.
  Emitting an event with no handlers should do nothing (not raise).

```python
emitter = EventEmitter()
calls = []
emitter.on("login", lambda user: calls.append(f"welcome {user}"))
emitter.on("login", lambda user: calls.append(f"log: {user} logged in"))
emitter.emit("login", "Alice")
# calls == ["welcome Alice", "log: Alice logged in"]
```

## 3. Dependency Inversion — `ReportEngine`

Define an abstract base class `ReportFormatter` with an abstract method
`format(self, title, rows)` where `rows` is a list of dicts.

Define `CSVFormatter(ReportFormatter)` whose `format` returns a string:
first line `f"# {title}"`, second line is the comma-joined keys of the
first row, then one comma-joined-values line per row, all joined with
`"\n"`. Return `""` if `rows` is empty.

Define `ReportEngine` with `__init__(self, formatter)` storing the
injected `formatter`, and `generate(self, title, rows)` that calls
`self.formatter.format(title, rows)`. Swapping the formatter should
require no changes to `ReportEngine` (Dependency Inversion Principle).

---

Edit `exercise.py` and fill in each class where you see `# TODO`. Then
run the tests to check your work.
