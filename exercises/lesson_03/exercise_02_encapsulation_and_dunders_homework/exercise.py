class Account:
    """Demonstrates public, protected (_), and private (__) attributes."""

    def __init__(self):
        # TODO: set self.balance = 1000, self._limit = 500, self.__pin = 1234
        pass

    def check_pin(self, pin):
        """Return True if pin matches the private __pin attribute."""
        # TODO: replace the line below with your solution
        pass


class Person:
    """Demonstrates a validated property with a deleter."""

    def __init__(self, name, age):
        # TODO: store name directly; assign age through the property (self.age = age)
        pass

    @property
    def age(self):
        # TODO: return the stored value
        pass

    @age.setter
    def age(self, value):
        """Raise ValueError("Age can't be negative") if value < 0."""
        # TODO: replace the line below with your solution
        pass

    @age.deleter
    def age(self):
        """Remove the stored age attribute."""
        # TODO: replace the line below with your solution
        pass


class Vector2:
    """A 2D vector supporting +, -, *, and ==."""

    def __init__(self, x, y):
        # TODO: store x and y
        pass

    def __add__(self, other):
        """Return a new Vector2(self.x + other.x, self.y + other.y)"""
        # TODO: replace the line below with your solution
        pass

    def __sub__(self, other):
        """Return a new Vector2(self.x - other.x, self.y - other.y)"""
        # TODO: replace the line below with your solution
        pass

    def __mul__(self, scalar):
        """Return a new Vector2(self.x * scalar, self.y * scalar)"""
        # TODO: replace the line below with your solution
        pass

    def __eq__(self, other):
        """Return True if self.x == other.x and self.y == other.y"""
        # TODO: replace the line below with your solution
        pass


class Wallet:
    """A collection of cash amounts that supports len() and iteration."""

    def __init__(self):
        # TODO: create a new, empty list for self._amounts
        pass

    def add(self, amount):
        """Append amount to self._amounts."""
        # TODO: replace the line below with your solution
        pass

    def __len__(self):
        """Return the number of amounts stored."""
        # TODO: replace the line below with your solution
        pass

    def __iter__(self):
        """Return an iterator over self._amounts."""
        # TODO: replace the line below with your solution
        pass
