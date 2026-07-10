import json


class A:
    def hello(self):
        return "A"


class B(A):
    def hello(self):
        return "B→" + super().hello()


class C(A):
    def hello(self):
        return "C→" + super().hello()


class D(B, C):
    def hello(self):
        return "D→" + super().hello()


def get_mro_names(cls):
    """Return a list of class names (strings) from cls.__mro__, in order."""
    # TODO: replace the line below with your solution
    pass


class LogMixin:
    """Mixin: adds a log() method that appends to self.logs."""

    def log(self, msg):
        """Append f"[{type(self).__name__}] {msg}" to self.logs."""
        # TODO: replace the line below with your solution
        pass


class JSONMixin:
    """Mixin: adds to_dict()/to_json(), excluding the 'logs' key."""

    def to_dict(self):
        """Return a copy of self.__dict__ without the 'logs' key."""
        # TODO: replace the line below with your solution
        pass

    def to_json(self):
        """Return json.dumps(self.to_dict())"""
        # TODO: replace the line below with your solution
        pass


class User(LogMixin, JSONMixin):
    def __init__(self, name, email):
        # TODO: store name, email, and a NEW empty list for self.logs
        pass

    def register(self):
        """Call self.log(f"New user: {self.name}"), then return self.to_json()."""
        # TODO: replace the line below with your solution
        pass
