import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
sys.modules.pop("exercise", None)

import json

from exercise import D, get_mro_names, LogMixin, JSONMixin, User


def test_mro_hello_output():
    assert D().hello() == "D→B→C→A"


def test_get_mro_names():
    assert get_mro_names(D) == ["D", "B", "C", "A", "object"]


def test_user_is_instance_of_both_mixins():
    u = User("Alice", "alice@example.com")
    assert isinstance(u, LogMixin)
    assert isinstance(u, JSONMixin)


def test_user_register_logs_and_returns_json():
    u = User("Alice", "alice@example.com")
    result = u.register()

    assert u.logs == ["[User] New user: Alice"]

    data = json.loads(result)
    assert data == {"name": "Alice", "email": "alice@example.com"}


def test_json_mixin_to_dict_excludes_logs():
    u = User("Bob", "bob@example.com")
    u.log("some event")
    d = u.to_dict()
    assert "logs" not in d
    assert d == {"name": "Bob", "email": "bob@example.com"}
