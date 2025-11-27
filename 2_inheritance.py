"""
Inheritance in Python
======================
This file demonstrates:
- Single inheritance
- Multi-level inheritance
- Multiple inheritance
- Method overriding
- super() function
- Method Resolution Order (MRO)
"""


# Example 1: Single Inheritance
class Animal:
    """Base class for all animals"""

    def __init__(self, name, species):
        """Initialize animal with name and species"""
        self.name = name
        self.species = species

    def make_sound(self):
        """Generic sound method"""
        return f"{self.name} makes a sound"

    def info(self):
        """Return animal information"""
        return f"{self.name} is a {self.species}"


class Dog(Animal):
    """Dog class inherits from Animal"""

    def __init__(self, name, breed):
        """Initialize dog with name and breed"""
        super().__init__(name, "Dog")  # Call parent constructor
        self.breed = breed

    def make_sound(self):
        """Override parent method"""
        return f"{self.name} barks: Woof! Woof!"

    def fetch(self):
        """Dog-specific method"""
        return f"{self.name} is fetching the ball!"


class Cat(Animal):
    """Cat class inherits from Animal"""

    def __init__(self, name, color):
        """Initialize cat with name and color"""
        super().__init__(name, "Cat")
        self.color = color

    def make_sound(self):
        """Override parent method"""
        return f"{self.name} meows: Meow!"

    def climb(self):
        """Cat-specific method"""
        return f"{self.name} is climbing a tree!"


# Example 2: Multi-level Inheritance
class Vehicle:
    """Base vehicle class"""

    def __init__(self, brand, model):
        """Initialize vehicle"""
        self.brand = brand
        self.model = model

    def start(self):
        """Start the vehicle"""
        return f"{self.brand} {self.model} is starting..."

    def stop(self):
        """Stop the vehicle"""
        return f"{self.brand} {self.model} is stopping..."


class Car(Vehicle):
    """Car inherits from Vehicle"""

    def __init__(self, brand, model, num_doors):
        """Initialize car"""
        super().__init__(brand, model)
        self.num_doors = num_doors

    def honk(self):
        """Car honk method"""
        return "Beep! Beep!"


class ElectricCar(Car):
    """ElectricCar inherits from Car (multi-level)"""

    def __init__(self, brand, model, num_doors, battery_capacity):
        """Initialize electric car"""
        super().__init__(brand, model, num_doors)
        self.battery_capacity = battery_capacity

    def charge(self):
        """Electric car specific method"""
        return f"Charging {self.brand} {self.model} with {self.battery_capacity}kWh battery"

    def start(self):
        """Override start method"""
        return f"{self.brand} {self.model} is starting silently..."


# Example 3: Multiple Inheritance
class Flyable:
    """Mixin class for flying capability"""

    def fly(self):
        """Flying method"""
        return "Flying in the sky!"


class Swimmable:
    """Mixin class for swimming capability"""

    def swim(self):
        """Swimming method"""
        return "Swimming in the water!"


class Duck(Animal, Flyable, Swimmable):
    """Duck can fly and swim (multiple inheritance)"""

    def __init__(self, name):
        """Initialize duck"""
        super().__init__(name, "Duck")

    def make_sound(self):
        """Override sound method"""
        return f"{self.name} quacks: Quack! Quack!"


# Example 4: Diamond Problem Resolution
class A:
    """Base class A"""

    def method(self):
        return "Method from A"


class B(A):
    """B inherits from A"""

    def method(self):
        return "Method from B"


class C(A):
    """C inherits from A"""

    def method(self):
        return "Method from C"


class D(B, C):
    """D inherits from both B and C (diamond problem)"""
    pass


# Demo Usage
if __name__ == "__main__":
    print("=" * 50)
    print("EXAMPLE 1: Single Inheritance")
    print("=" * 50)

    dog = Dog("Buddy", "Golden Retriever")
    cat = Cat("Whiskers", "Orange")

    print(dog.info())
    print(dog.make_sound())
    print(dog.fetch())

    print(f"\n{cat.info()}")
    print(cat.make_sound())
    print(cat.climb())

    print("\n" + "=" * 50)
    print("EXAMPLE 2: Multi-level Inheritance")
    print("=" * 50)

    tesla = ElectricCar("Tesla", "Model 3", 4, 75)
    print(tesla.start())  # Overridden method
    print(tesla.honk())   # Inherited from Car
    print(tesla.charge()) # Own method
    print(tesla.stop())   # Inherited from Vehicle

    print("\n" + "=" * 50)
    print("EXAMPLE 3: Multiple Inheritance")
    print("=" * 50)

    donald = Duck("Donald")
    print(donald.info())
    print(donald.make_sound())
    print(donald.fly())
    print(donald.swim())

    print("\n" + "=" * 50)
    print("EXAMPLE 4: Method Resolution Order (MRO)")
    print("=" * 50)

    d = D()
    print(f"D's method result: {d.method()}")
    print(f"MRO for D: {[cls.__name__ for cls in D.__mro__]}")
    # MRO uses C3 linearization: D -> B -> C -> A -> object
