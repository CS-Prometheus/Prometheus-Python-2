class Temperature:
    """A temperature in Celsius, validated so it can never go below absolute zero."""

    def __init__(self, celsius=0):
        # TODO: assign through the setter: self.celsius = celsius
        pass

    @property
    def celsius(self):
        # TODO: return the stored value (e.g. self._celsius)
        pass

    @celsius.setter
    def celsius(self, value):
        """
        Raise TypeError if value isn't an int/float.
        Raise ValueError if value < -273.15.
        Otherwise store it.
        """
        # TODO: replace the line below with your solution
        pass

    @property
    def fahrenheit(self):
        """Read-only: self.celsius * 9 / 5 + 32"""
        # TODO: replace the line below with your solution
        pass


class Vector:
    """A 2D vector supporting equality and magnitude-based ordering."""

    def __init__(self, x, y):
        # TODO: store x and y
        pass

    def magnitude(self):
        """Return (self.x ** 2 + self.y ** 2) ** 0.5"""
        # TODO: replace the line below with your solution
        pass

    def __eq__(self, other):
        """Return True if self.x == other.x and self.y == other.y"""
        # TODO: replace the line below with your solution
        pass

    def __lt__(self, other):
        """Return True if self.magnitude() < other.magnitude()"""
        # TODO: replace the line below with your solution
        pass
