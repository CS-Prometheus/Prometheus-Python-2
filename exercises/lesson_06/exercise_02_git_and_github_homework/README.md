# Exercise 02 — Git & GitHub (Homework)

*Lesson 6, Day 6*

More Git-flavored functions, this time parsing text the way you'd see it
come out of real Git commands.

## 1. `parse_git_status`

Write a function `parse_git_status(output)` that parses `git status
--short` style output (one `"XY filename"` line per line, e.g. `" M
main.py"` for modified or `"?? notes.txt"` for untracked) into a dict
mapping each status code to a list of filenames, in the order they
appear. Strip extra whitespace from the status code.

```python
parse_git_status(" M main.py\n?? notes.txt\nA  new_file.py\n")
# {"M": ["main.py"], "??": ["notes.txt"], "A": ["new_file.py"]}
```

## 2. `strip_conflict_markers`

Write a function `strip_conflict_markers(text, keep="ours")` that takes
text containing Git conflict markers:

```
<<<<<<< HEAD
name = "Alice"
=======
name = "Bob"
>>>>>>> feature/rename
```

and returns just the kept side's content (no markers), stripped of
leading/trailing whitespace. `keep="ours"` returns the content between
`<<<<<<<` and `=======` (here, `name = "Alice"`); `keep="theirs"` returns
the content between `=======` and `>>>>>>>` (here, `name = "Bob"`). If
there are no conflict markers in `text`, return `text` unchanged
(stripped).

## 3. `pretty_log`

Write a function `pretty_log(commits)` that takes a list of dicts like
`{"hash": "a1b2c3d", "message": "feat: initial commit"}` and returns a
list of `git log --oneline` style strings: `f"{hash} {message}"` for each
commit, in the same order.

---

Edit `exercise.py` and fill in each function where you see `# TODO`. Then
run the tests to check your work.
