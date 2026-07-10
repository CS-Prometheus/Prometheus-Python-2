class Animal:
    """Base class: every animal has a name and a sound."""

    def __init__(self, name, sound):
        # TODO: store name and sound as instance attributes
        pass

    def speak(self):
        """Return f"{self.name} says {self.sound}!" """
        # TODO: replace the line below with your solution
        pass


class Dog(Animal):
    """A Dog IS-A Animal, and can also fetch."""

    def fetch(self, item):
        """Return f"{self.name} fetched the {item}!" """
        # TODO: replace the line below with your solution
        pass


class Cat(Animal):
    """A Cat IS-A Animal, and can also purr."""

    def purr(self):
        """Return f"{self.name} purrs..." """
        # TODO: replace the line below with your solution
        pass


# --- Part 2: three-level inheritance chain using super() ---

class Animal2:
    """Base class for the three-level chain below."""

    def __init__(self, name):
        # TODO: store name as an instance attribute
        pass


class Dog2(Animal2):
    """Dog2 IS-A Animal2, adding a breed."""

    def __init__(self, name, breed):
        # TODO: call super().__init__(name), then store breed
        pass


class GuideDog(Dog2):
    """GuideDog IS-A Dog2, adding an owner."""

    def __init__(self, name, breed, owner):
        # TODO: call super().__init__(name, breed), then store owner
        pass
