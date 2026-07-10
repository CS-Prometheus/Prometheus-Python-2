class BankAccount:
    """A simple bank account that tracks a balance for its owner."""

    def __init__(self, owner, balance=0):
        # TODO: store owner and balance as instance attributes
        pass

    def deposit(self, amount):
        """Add amount to balance and return the new balance."""
        # TODO: replace the line below with your solution
        pass

    def withdraw(self, amount):
        """
        Subtract amount from balance and return the new balance.
        Raise ValueError("Insufficient funds") if amount > balance,
        without changing the balance.
        """
        # TODO: replace the line below with your solution
        pass

    def __str__(self):
        """Return f"{self.owner}'s account: ${self.balance:.2f}" """
        # TODO: replace the line below with your solution
        pass


class Playlist:
    """
    Each Playlist instance owns its OWN songs list -- never share a single
    mutable list across instances.
    """

    def __init__(self, name):
        # TODO: store name, and create a NEW empty list for self.songs
        pass

    def add_song(self, song):
        """Append song to self.songs."""
        # TODO: replace the line below with your solution
        pass


class Book:
    """A book with a developer-friendly, eval-able __repr__."""

    def __init__(self, title, author):
        # TODO: store title and author as instance attributes
        pass

    def __repr__(self):
        """Return f"Book(title={self.title!r}, author={self.author!r})" """
        # TODO: replace the line below with your solution
        pass


def compare_identity(a, b):
    """
    Return a tuple (equal, same_object) where:
      - equal is True if a == b
      - same_object is True if a is b
    """
    # TODO: replace the line below with your solution
    pass
