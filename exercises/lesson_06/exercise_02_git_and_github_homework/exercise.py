def parse_git_status(output):
    """
    Parse `git status --short` style output into a dict mapping each
    status code to a list of filenames, in order of appearance.
    """
    # TODO: replace the line below with your solution
    pass


def strip_conflict_markers(text, keep="ours"):
    """
    Strip Git conflict markers from text, returning only the "ours" or
    "theirs" side (stripped of whitespace). If there are no conflict
    markers, return text unchanged (stripped).
    """
    # TODO: replace the line below with your solution
    pass


def pretty_log(commits):
    """
    Given a list of {"hash": ..., "message": ...} dicts, return a list of
    "hash message" strings, in the same order.
    """
    # TODO: replace the line below with your solution
    pass
