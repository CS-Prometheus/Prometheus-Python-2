from dataclasses import dataclass, field
from typing import Protocol


# TODO: add @dataclass(order=True) above this class
class Student:
    # TODO: add fields: name: str, gpa: float, courses: list = field(default_factory=list)

    def add_course(self, course):
        """Append course to self.courses."""
        # TODO: replace the line below with your solution
        pass

    def is_honor_roll(self):
        """Return True if self.gpa >= 3.7"""
        # TODO: replace the line below with your solution
        pass


class Serializable(Protocol):
    """Structural interface: anything with a matching to_dict() satisfies this."""

    def to_dict(self) -> dict:
        ...


def save_all(items):
    """Return a list of item.to_dict() for every item, in order."""
    # TODO: replace the line below with your solution
    pass


class PluginBase:
    _plugins = {}

    def __init_subclass__(cls, plugin_name=None, **kwargs):
        super().__init_subclass__(**kwargs)
        # TODO: if plugin_name was given, register cls in PluginBase._plugins
        pass

    @classmethod
    def get_plugin(cls, name):
        """Return cls._plugins.get(name)."""
        # TODO: replace the line below with your solution
        pass


class PDFPlugin(PluginBase, plugin_name="pdf"):
    def process(self):
        # TODO: replace the line below with your solution
        pass


class CSVPlugin(PluginBase, plugin_name="csv"):
    def process(self):
        # TODO: replace the line below with your solution
        pass
