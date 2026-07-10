import functools

CALL_LOG = []


def log_calls(func):
    """
    Decorator: before calling func, append f"call:{func.__name__}" to
    CALL_LOG. Use functools.wraps to preserve metadata.
    """
    # TODO: replace the line below with your solution
    pass


def memoize(func):
    """
    Decorator: cache results in a dict keyed by the args tuple, so repeat
    calls with the same arguments only call func once. Use functools.wraps.
    """
    # TODO: replace the line below with your solution
    pass


def flatten_gen(nested):
    """Generator: flatten an arbitrarily nested list using yield from."""
    # TODO: replace this stub with a real generator (use `yield` / `yield from`)
    return
    yield  # pragma: no cover


def fibonacci():
    """Infinite generator: yield the Fibonacci sequence forever."""
    # TODO: replace this stub with a real generator (use `yield`)
    return
    yield  # pragma: no cover
