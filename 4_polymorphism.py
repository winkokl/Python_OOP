"""
Polymorphism in Python
=======================
This file demonstrates:
- Method overriding
- Duck typing
- Operator overloading (magic methods)
- Polymorphism with inheritance
- Polymorphism without inheritance
"""


# Example 1: Polymorphism with Inheritance
class Shape:
    """Base shape class"""

    def __init__(self, color):
        """Initialize shape with color"""
        self.color = color

    def area(self):
        """Calculate area - to be overridden"""
        raise NotImplementedError("Subclass must implement area()")

    def perimeter(self):
        """Calculate perimeter - to be overridden"""
        raise NotImplementedError("Subclass must implement perimeter()")

    def describe(self):
        """Describe the shape"""
        return f"A {self.color} shape"


class Circle(Shape):
    """Circle class"""

    def __init__(self, color, radius):
        """Initialize circle"""
        super().__init__(color)
        self.radius = radius

    def area(self):
        """Calculate circle area"""
        return 3.14159 * self.radius ** 2

    def perimeter(self):
        """Calculate circle circumference"""
        return 2 * 3.14159 * self.radius

    def describe(self):
        """Describe circle"""
        return f"A {self.color} circle with radius {self.radius}"


class Rectangle(Shape):
    """Rectangle class"""

    def __init__(self, color, width, height):
        """Initialize rectangle"""
        super().__init__(color)
        self.width = width
        self.height = height

    def area(self):
        """Calculate rectangle area"""
        return self.width * self.height

    def perimeter(self):
        """Calculate rectangle perimeter"""
        return 2 * (self.width + self.height)

    def describe(self):
        """Describe rectangle"""
        return f"A {self.color} rectangle ({self.width}x{self.height})"


class Triangle(Shape):
    """Triangle class"""

    def __init__(self, color, base, height, side1, side2, side3):
        """Initialize triangle"""
        super().__init__(color)
        self.base = base
        self.height = height
        self.side1 = side1
        self.side2 = side2
        self.side3 = side3

    def area(self):
        """Calculate triangle area"""
        return 0.5 * self.base * self.height

    def perimeter(self):
        """Calculate triangle perimeter"""
        return self.side1 + self.side2 + self.side3

    def describe(self):
        """Describe triangle"""
        return f"A {self.color} triangle"


# Example 2: Duck Typing (Polymorphism without Inheritance)
class Dog:
    """Dog class"""

    def speak(self):
        return "Woof!"


class Cat:
    """Cat class"""

    def speak(self):
        return "Meow!"


class Cow:
    """Cow class"""

    def speak(self):
        return "Moo!"


class Robot:
    """Robot class - not an animal but has speak method"""

    def speak(self):
        return "Beep boop!"


def make_it_speak(entity):
    """Function that works with any object that has a speak() method"""
    return entity.speak()


# Example 3: Operator Overloading (Magic Methods)
class Vector:
    """2D Vector class with operator overloading"""

    def __init__(self, x, y):
        """Initialize vector"""
        self.x = x
        self.y = y

    def __add__(self, other):
        """Overload + operator"""
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        """Overload - operator"""
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar):
        """Overload * operator (scalar multiplication)"""
        return Vector(self.x * scalar, self.y * scalar)

    def __eq__(self, other):
        """Overload == operator"""
        return self.x == other.x and self.y == other.y

    def __str__(self):
        """String representation"""
        return f"Vector({self.x}, {self.y})"

    def __repr__(self):
        """Official string representation"""
        return f"Vector({self.x}, {self.y})"

    def __len__(self):
        """Overload len() - returns magnitude"""
        return int((self.x ** 2 + self.y ** 2) ** 0.5)


class Money:
    """Money class with operator overloading"""

    def __init__(self, amount, currency="USD"):
        """Initialize money"""
        self.amount = amount
        self.currency = currency

    def __add__(self, other):
        """Add two money objects"""
        if self.currency != other.currency:
            raise ValueError("Cannot add different currencies")
        return Money(self.amount + other.amount, self.currency)

    def __sub__(self, other):
        """Subtract money"""
        if self.currency != other.currency:
            raise ValueError("Cannot subtract different currencies")
        return Money(self.amount - other.amount, self.currency)

    def __mul__(self, multiplier):
        """Multiply money by a number"""
        return Money(self.amount * multiplier, self.currency)

    def __lt__(self, other):
        """Less than comparison"""
        if self.currency != other.currency:
            raise ValueError("Cannot compare different currencies")
        return self.amount < other.amount

    def __gt__(self, other):
        """Greater than comparison"""
        if self.currency != other.currency:
            raise ValueError("Cannot compare different currencies")
        return self.amount > other.amount

    def __str__(self):
        """String representation"""
        return f"{self.currency} {self.amount:.2f}"


# Example 4: Polymorphic Functions
def print_shape_info(shape):
    """Function that works with any shape object"""
    print(f"Description: {shape.describe()}")
    print(f"Area: {shape.area():.2f}")
    print(f"Perimeter: {shape.perimeter():.2f}")


def calculate_total_area(shapes):
    """Calculate total area of multiple shapes"""
    return sum(shape.area() for shape in shapes)


# Demo Usage
if __name__ == "__main__":
    print("=" * 50)
    print("EXAMPLE 1: Polymorphism with Inheritance")
    print("=" * 50)

    shapes = [
        Circle("red", 5),
        Rectangle("blue", 4, 6),
        Triangle("green", 3, 4, 3, 4, 5)
    ]

    for shape in shapes:
        print_shape_info(shape)
        print()

    print(f"Total area of all shapes: {calculate_total_area(shapes):.2f}")

    print("\n" + "=" * 50)
    print("EXAMPLE 2: Duck Typing")
    print("=" * 50)

    # Different classes, same interface (speak method)
    entities = [Dog(), Cat(), Cow(), Robot()]

    for entity in entities:
        print(f"{entity.__class__.__name__} says: {make_it_speak(entity)}")

    print("\n" + "=" * 50)
    print("EXAMPLE 3: Operator Overloading - Vectors")
    print("=" * 50)

    v1 = Vector(3, 4)
    v2 = Vector(1, 2)

    print(f"v1 = {v1}")
    print(f"v2 = {v2}")
    print(f"v1 + v2 = {v1 + v2}")
    print(f"v1 - v2 = {v1 - v2}")
    print(f"v1 * 3 = {v1 * 3}")
    print(f"v1 == v2: {v1 == v2}")
    print(f"Magnitude of v1: {len(v1)}")

    print("\n" + "=" * 50)
    print("EXAMPLE 4: Operator Overloading - Money")
    print("=" * 50)

    price1 = Money(50.00)
    price2 = Money(30.00)

    print(f"Price 1: {price1}")
    print(f"Price 2: {price2}")
    print(f"Total: {price1 + price2}")
    print(f"Difference: {price1 - price2}")
    print(f"Double price1: {price1 * 2}")
    print(f"Price1 > Price2: {price1 > price2}")
