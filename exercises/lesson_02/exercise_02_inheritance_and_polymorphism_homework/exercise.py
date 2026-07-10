import math


class Shape:
    """Base class. area() defaults to 0 -- subclasses should override it."""

    def area(self):
        # TODO: replace the line below with your solution
        pass


class Circle(Shape):
    def __init__(self, radius):
        # TODO: store radius
        pass

    def area(self):
        """Return math.pi * self.radius ** 2 (OVERRIDES Shape.area)."""
        # TODO: replace the line below with your solution
        pass


class Square(Shape):
    def __init__(self, side):
        # TODO: store side
        pass

    def area(self):
        """Return self.side ** 2 (OVERRIDES Shape.area)."""
        # TODO: replace the line below with your solution
        pass


class Vehicle:
    def start(self):
        return "Engine started"


class Car(Vehicle):
    """EXTENDS Vehicle.start -- calls super() then adds more."""

    def start(self):
        # TODO: call super().start(), then return it + ", seatbelt reminder!"
        pass


class Truck(Vehicle):
    """REPLACES Vehicle.start entirely -- no call to super()."""

    def start(self):
        # TODO: replace the line below with your solution
        pass


def total_area(shapes):
    """Return the sum of .area() across every shape in the list."""
    # TODO: replace the line below with your solution
    pass


def is_a(obj, cls):
    """Return True if obj is an instance of cls (or a subclass of cls)."""
    # TODO: replace the line below with your solution
    pass


def is_subclass(child, parent):
    """Return True if child is a subclass of parent."""
    # TODO: replace the line below with your solution
    pass
