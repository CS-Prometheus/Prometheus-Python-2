# Electronics and Food are provided (simplified versions of yesterday's
# classwork) so you can focus on the Inventory service below.


class Product:
    def __init__(self, sku, name, price, quantity=0):
        self.sku = sku
        self.name = name
        self.price = price
        self.quantity = quantity

    @property
    def total_value(self):
        return self.price * self.quantity


class Electronics(Product):
    def __init__(self, sku, name, price, quantity=0, warranty_years=1):
        super().__init__(sku, name, price, quantity)
        self.warranty_years = warranty_years


class Food(Product):
    def __init__(self, sku, name, price, quantity=0, expiry=None):
        super().__init__(sku, name, price, quantity)
        self.expiry = expiry


class InMemoryStorage:
    def __init__(self):
        # TODO: create a new empty list for self._data
        pass

    def save(self, products):
        """Store a COPY of products into self._data."""
        # TODO: replace the line below with your solution
        pass

    def load(self):
        """Return a COPY of self._data."""
        # TODO: replace the line below with your solution
        pass


class ListNotifier:
    def __init__(self):
        # TODO: create a new empty list for self.alerts
        pass

    def alert(self, message):
        """Append message to self.alerts."""
        # TODO: replace the line below with your solution
        pass


class Inventory:
    LOW_STOCK_THRESHOLD = 5

    def __init__(self, storage, notifier=None):
        # TODO: create a new empty dict for self._products;
        # store the injected storage and notifier
        pass

    def add_product(self, product):
        """
        Store product keyed by product.sku in self._products, then call
        self._storage.save(list(self._products.values())).
        """
        # TODO: replace the line below with your solution
        pass

    def sell(self, sku, qty):
        """
        Raise KeyError(f"SKU not found: {sku}") if sku is missing.
        Otherwise subtract qty from that product's quantity, save via
        storage, and -- if a notifier was injected and the new quantity
        is below LOW_STOCK_THRESHOLD -- call
        self._notifier.alert(f"Low stock: {product.name} ({product.quantity} left)").
        """
        # TODO: replace the line below with your solution
        pass

    def search(self, query):
        """Return products whose name contains query, case-insensitively."""
        # TODO: replace the line below with your solution
        pass

    def filter_by_type(self, product_type):
        """Return products that are instances of product_type."""
        # TODO: replace the line below with your solution
        pass

    def low_stock(self):
        """Return products with quantity < LOW_STOCK_THRESHOLD."""
        # TODO: replace the line below with your solution
        pass

    def sorted_by(self, key="name", reverse=False):
        """
        Return all products sorted by "name", "price", or "value"
        (total_value). Unknown keys fall back to "name".
        """
        # TODO: replace the line below with your solution
        pass
