# Exercise 02 — Advanced OOP (Homework)

*Lesson 9, Day 9*

Write your answers as Python code by filling in the classes in
`exercise.py`. Test each one by running the tests.

## 1. `Student` — `@dataclass`

Using `@dataclass(order=True)`, define a class `Student` with fields
`name: str`, `gpa: float`, `courses: list` (default an empty list --
remember to use `field(default_factory=list)` so every student gets
their **own** list, not a shared one!).

Add a regular method `add_course(self, course)` that appends `course` to
`self.courses`, and a method `is_honor_roll(self)` that returns `True` if
`self.gpa >= 3.7`.

`order=True` should make `Student` instances sortable/comparable based on
field order (`name` first, then `gpa`, then `courses`).

## 2. `Serializable` Protocol + `save_all`

Define a `Protocol` class `Serializable` (from `typing`) with an abstract
method signature `to_dict(self) -> dict: ...`.

Write a function `save_all(items)` that takes a list of objects (each
with a `to_dict()` method -- they don't need to inherit from
`Serializable`, just have the right method) and returns a list of their
`.to_dict()` results, in order.

## 3. `PluginBase` — `__init_subclass__` Registry

Define a class `PluginBase` with a class-level dict `_plugins = {}`, and
a `__init_subclass__(cls, plugin_name=None, **kwargs)` classmethod-style
hook that calls `super().__init_subclass__(**kwargs)`, then, if
`plugin_name` was given, registers `cls` in `PluginBase._plugins[plugin_name]`.

Also give it a `classmethod get_plugin(cls, name)` that returns
`cls._plugins.get(name)`.

Define `PDFPlugin(PluginBase, plugin_name="pdf")` with a method
`process(self)` returning `"Processing PDF"`, and `CSVPlugin(PluginBase,
plugin_name="csv")` with `process(self)` returning `"Processing CSV"`.
Both should auto-register just by being defined -- no manual registration
call needed.

---

Edit `exercise.py` and fill in each class/function where you see
`# TODO`. Then run the tests to check your work.
