import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
sys.modules.pop("exercise", None)

from exercise import format_commit_message, is_conventional_commit, branch_name


def test_format_commit_message():
    assert (
        format_commit_message("feat", "auth", "add JWT token refresh endpoint")
        == "feat(auth): add JWT token refresh endpoint"
    )


def test_format_commit_message_fix():
    assert format_commit_message("fix", "cart", "prevent duplicate checkout") == (
        "fix(cart): prevent duplicate checkout"
    )


def test_is_conventional_commit_true():
    assert is_conventional_commit("feat(cart): add checkout button") is True
    assert is_conventional_commit("docs(readme): add install steps") is True
    assert is_conventional_commit("chore(deps): bump requests") is True


def test_is_conventional_commit_false_vague():
    assert is_conventional_commit("fix stuff") is False
    assert is_conventional_commit("update") is False
    assert is_conventional_commit("wip") is False


def test_is_conventional_commit_unknown_type():
    assert is_conventional_commit("banana(cart): add checkout button") is False


def test_branch_name_basic():
    assert branch_name("feat", "add calculator") == "feat/add-calculator"


def test_branch_name_mixed_case():
    assert branch_name("fix", "Login Bug") == "fix/login-bug"
