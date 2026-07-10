import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
sys.modules.pop("exercise", None)

from exercise import parse_git_status, strip_conflict_markers, pretty_log


def test_parse_git_status_basic():
    output = " M main.py\n?? notes.txt\nA  new_file.py\n"
    assert parse_git_status(output) == {
        "M": ["main.py"],
        "??": ["notes.txt"],
        "A": ["new_file.py"],
    }


def test_parse_git_status_groups_same_code():
    output = " M main.py\n M utils.py\n"
    assert parse_git_status(output) == {"M": ["main.py", "utils.py"]}


def test_parse_git_status_empty():
    assert parse_git_status("") == {}


CONFLICT_TEXT = """<<<<<<< HEAD
name = "Alice"
=======
name = "Bob"
>>>>>>> feature/rename
"""


def test_strip_conflict_markers_ours():
    assert strip_conflict_markers(CONFLICT_TEXT, keep="ours") == 'name = "Alice"'


def test_strip_conflict_markers_theirs():
    assert strip_conflict_markers(CONFLICT_TEXT, keep="theirs") == 'name = "Bob"'


def test_strip_conflict_markers_no_conflict():
    text = "name = \"Alice\"\n"
    assert strip_conflict_markers(text) == 'name = "Alice"'


def test_pretty_log():
    commits = [
        {"hash": "a1b2c3d", "message": "feat: initial commit"},
        {"hash": "d4e5f6g", "message": "fix: typo"},
    ]
    assert pretty_log(commits) == [
        "a1b2c3d feat: initial commit",
        "d4e5f6g fix: typo",
    ]


def test_pretty_log_empty():
    assert pretty_log([]) == []
