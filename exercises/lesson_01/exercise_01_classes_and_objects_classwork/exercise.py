class Dog:
    """
    A Dog has a class variable `species` shared by every instance, and
    instance attributes `name`, `breed`, `age` that are unique to each dog.
    """

    # TODO: set the class variable species = "Canis lupus familiaris"

    def __init__(self, name, breed, age):
        # TODO: store name, breed, and age as instance attributes
        pass

    def bark(self):
        """Return f"{self.name} says: Woof!" """
        # TODO: replace the line below with your solution
        pass


class Counter:
    """
    Each Counter instance tracks its own count, independent of any other
    Counter instance.
    """

    def __init__(self):
        # TODO: set an instance attribute `count` to 0
        pass

    def increment(self):
        """Add 1 to self.count."""
        # TODO: replace the line below with your solution
        pass

    def value(self):
        """Return the current count."""
        # TODO: replace the line below with your solution
        pass


class Point:
    """A simple 2D point with a friendly string representation."""

    def __init__(self, x, y):
        # TODO: store x and y as instance attributes
        pass

    def __str__(self):
        """Return f"Point({self.x}, {self.y})" """
        # TODO: replace the line below with your solution
        pass
