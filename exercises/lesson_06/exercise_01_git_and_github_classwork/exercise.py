import re

CONVENTIONAL_TYPES = ("feat", "fix", "docs", "style", "refactor", "test", "chore", "perf", "ci")


def format_commit_message(type_, scope, description):
    """Return f"{type_}({scope}): {description}" """
    # TODO: replace the line below with your solution
    pass


def is_conventional_commit(message):
    """
    Return True if message matches "type(scope): description" where
    type is one of CONVENTIONAL_TYPES.
    """
    # TODO: replace the line below with your solution
    pass


def branch_name(kind, description):
    """
    Return f"{kind}/{slug}" where slug is description lowercased with
    spaces replaced by hyphens.
    """
    # TODO: replace the line below with your solution
    pass
