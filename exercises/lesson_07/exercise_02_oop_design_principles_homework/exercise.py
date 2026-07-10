from abc import ABC, abstractmethod


class Circle:
    def __init__(self, **kwargs):
        self.__dict__.update(kwargs)


class Square:
    def __init__(self, **kwargs):
        self.__dict__.update(kwargs)


class Triangle:
    def __init__(self, **kwargs):
        self.__dict__.update(kwargs)


class ShapeFactory:
    _registry = {"circle": Circle, "rect": Square, "tri": Triangle}

    @classmethod
    def create(cls, shape_type, **kwargs):
        """
        Look up shape_type in cls._registry and construct that class with
        **kwargs. Raise ValueError(f"Unknown shape: {shape_type}") if not found.
        """
        # TODO: replace the line below with your solution
        pass


class EventEmitter:
    def __init__(self):
        # TODO: create a new empty dict for self._handlers
        pass

    def on(self, event, handler):
        """Register handler under event (events can have multiple handlers)."""
        # TODO: replace the line below with your solution
        pass

    def emit(self, event, *args, **kwargs):
        """Call every handler registered for event, in order, with *args/**kwargs."""
        # TODO: replace the line below with your solution
        pass


class ReportFormatter(ABC):
    @abstractmethod
    def format(self, title, rows):
        ...


class CSVFormatter(ReportFormatter):
    def format(self, title, rows):
        """
        Return "# {title}\\nheader1,header2\\nval1,val2\\n...".
        Return "" if rows is empty.
        """
        # TODO: replace the line below with your solution
        pass


class ReportEngine:
    def __init__(self, formatter):
        # TODO: store formatter
        pass

    def generate(self, title, rows):
        """Delegate to self.formatter.format(title, rows)."""
        # TODO: replace the line below with your solution
        pass
