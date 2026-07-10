import math
from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self):
        ...


class Circle(Shape):
    def __init__(self, radius):
        # TODO: store radius
        pass

    def area(self):
        """Return math.pi * self.radius ** 2"""
        # TODO: replace the line below with your solution
        pass


class Triangle(Shape):
    def __init__(self, base, height):
        # TODO: store base and height
        pass

    def area(self):
        """Return 0.5 * self.base * self.height"""
        # TODO: replace the line below with your solution
        pass


def total_area(shapes):
    """Return the sum of .area() across every shape in the list."""
    # TODO: replace the line below with your solution
    pass


class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount):
        ...


class CreditCard(PaymentStrategy):
    def __init__(self, card_num):
        # TODO: store card_num
        pass

    def pay(self, amount):
        """Return f"Charged ${amount:.2f} to card ending {self.card_num[-4:]}" """
        # TODO: replace the line below with your solution
        pass


class PayPal(PaymentStrategy):
    def __init__(self, email):
        # TODO: store email
        pass

    def pay(self, amount):
        """Return f"Sent ${amount:.2f} via PayPal to {self.email}" """
        # TODO: replace the line below with your solution
        pass


class ShoppingCart:
    def __init__(self, payment):
        # TODO: store payment, and create a new empty list for self._items
        pass

    def add(self, name, price):
        """Append (name, price) to self._items."""
        # TODO: replace the line below with your solution
        pass

    def checkout(self):
        """Sum all item prices, call self.payment.pay(total), return the result."""
        # TODO: replace the line below with your solution
        pass
