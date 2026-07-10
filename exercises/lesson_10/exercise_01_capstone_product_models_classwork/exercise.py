from abc import ABC, abstractmethod


class Product(ABC):
    def __init__(self, sku, name, price, quantity=0):
        self.sku = sku
        self.name = name
        # TODO: assign through the setters: self.price = price; self.quantity = quantity
        pass

    @property
    def price(self):
        # TODO: return the stored value
        pass

    @price.setter
    def price(self, value):
        """Raise ValueError (message containing "negative") if value < 0."""
        # TODO: replace the line below with your solution
        pass

    @property
    def quantity(self):
        # TODO: return the stored value
        pass

    @quantity.setter
    def quantity(self, value):
        """Raise ValueError if value < 0."""
        # TODO: replace the line below with your solution
        pass

    @abstractmethod
    def category_tax(self) -> float:
        ...

    @property
    def total_value(self):
        """Return self.price * self.quantity"""
        # TODO: replace the line below with your solution
        pass

    def __lt__(self, other):
        """Compare by name."""
        # TODO: replace the line below with your solution
        pass

    def __repr__(self):
        """Return f"{type(self).__name__}({self.sku!r})" """
        # TODO: replace the line below with your solution
        pass


class Electronics(Product):
    def __init__(self, sku, name, price, quantity=0, warranty_years=1):
        super().__init__(sku, name, price, quantity)
        # TODO: store warranty_years
        pass

    def category_tax(self):
        # TODO: replace the line below with your solution
        pass


class Food(Product):
    def __init__(self, sku, name, price, quantity=0, expiry=None):
        super().__init__(sku, name, price, quantity)
        # TODO: store expiry
        pass

    def category_tax(self):
        # TODO: replace the line below with your solution
        pass


class Clothing(Product):
    def __init__(self, sku, name, price, quantity=0, sizes=None):
        super().__init__(sku, name, price, quantity)
        # TODO: store self.sizes = sizes or ["S", "M", "L", "XL"]
        pass

    def category_tax(self):
        # TODO: replace the line below with your solution
        pass
