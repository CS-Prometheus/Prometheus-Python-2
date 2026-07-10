# Exercise 01 — Git & GitHub (Classwork)

*Lesson 6, Day 6*

This lesson is about Git commands you run in a real terminal -- but to
keep things auto-gradable, these exercises are Python functions that
model the *conventions* behind good Git usage. Fill in the functions in
`exercise.py`.

## 1. `format_commit_message`

Write a function `format_commit_message(type_, scope, description)` that
returns a [Conventional Commits](https://www.conventionalcommits.org/)
style message: `f"{type_}({scope}): {description}"`.

```python
format_commit_message("feat", "auth", "add JWT token refresh endpoint")
# "feat(auth): add JWT token refresh endpoint"
```

## 2. `is_conventional_commit`

Write a function `is_conventional_commit(message)` that returns `True` if
`message` matches the pattern `type(scope): description`, where `type` is
one of `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`,
`perf`, `ci`. Otherwise return `False`.

```python
is_conventional_commit("feat(cart): add checkout button")  # True
is_conventional_commit("fix stuff")                        # False
```

## 3. `branch_name`

Write a function `branch_name(kind, description)` that builds a branch
name in the form `f"{kind}/{slug}"`, where `slug` is `description`
lowercased with spaces replaced by hyphens.

```python
branch_name("feat", "add calculator")   # "feat/add-calculator"
branch_name("fix", "Login Bug")         # "fix/login-bug"
```

---

Edit `exercise.py` and fill in each function where you see `# TODO`. Then
run the tests to check your work.
