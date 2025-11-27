"""
Abstraction in Python
======================
This file demonstrates:
- Abstract Base Classes (ABC)
- Abstract methods
- Abstract properties
- Interface-like behavior
- Concrete implementations
"""

from abc import ABC, abstractmethod


# Example 1: Basic Abstract Class
class Animal(ABC):
    """Abstract base class for animals"""

    def __init__(self, name, age):
        """Initialize animal"""
        self.name = name
        self.age = age

    @abstractmethod
    def make_sound(self):
        """Abstract method - must be implemented by subclasses"""
        pass

    @abstractmethod
    def move(self):
        """Abstract method for movement"""
        pass

    def sleep(self):
        """Concrete method - inherited by all subclasses"""
        return f"{self.name} is sleeping..."


class Dog(Animal):
    """Concrete implementation of Animal"""

    def make_sound(self):
        """Implement abstract method"""
        return f"{self.name} barks: Woof!"

    def move(self):
        """Implement abstract method"""
        return f"{self.name} runs on four legs"


class Bird(Animal):
    """Concrete implementation of Animal"""

    def make_sound(self):
        """Implement abstract method"""
        return f"{self.name} chirps: Tweet!"

    def move(self):
        """Implement abstract method"""
        return f"{self.name} flies in the sky"


# Example 2: Abstract Class with Properties
class DatabaseConnection(ABC):
    """Abstract class for database connections"""

    @abstractmethod
    def connect(self):
        """Abstract method to establish connection"""
        pass

    @abstractmethod
    def disconnect(self):
        """Abstract method to close connection"""
        pass

    @abstractmethod
    def execute_query(self, query):
        """Abstract method to execute a query"""
        pass

    @property
    @abstractmethod
    def connection_string(self):
        """Abstract property"""
        pass


class MySQLConnection(DatabaseConnection):
    """Concrete MySQL implementation"""

    def __init__(self, host, database, user, password):
        """Initialize MySQL connection parameters"""
        self.host = host
        self.database = database
        self.user = user
        self.password = password
        self._connected = False

    def connect(self):
        """Connect to MySQL database"""
        self._connected = True
        return f"Connected to MySQL: {self.connection_string}"

    def disconnect(self):
        """Disconnect from MySQL"""
        self._connected = False
        return "Disconnected from MySQL"

    def execute_query(self, query):
        """Execute MySQL query"""
        if not self._connected:
            return "Error: Not connected to database"
        return f"Executing MySQL query: {query}"

    @property
    def connection_string(self):
        """Return connection string"""
        return f"mysql://{self.user}@{self.host}/{self.database}"


class PostgreSQLConnection(DatabaseConnection):
    """Concrete PostgreSQL implementation"""

    def __init__(self, host, database, user, password):
        """Initialize PostgreSQL connection parameters"""
        self.host = host
        self.database = database
        self.user = user
        self.password = password
        self._connected = False

    def connect(self):
        """Connect to PostgreSQL database"""
        self._connected = True
        return f"Connected to PostgreSQL: {self.connection_string}"

    def disconnect(self):
        """Disconnect from PostgreSQL"""
        self._connected = False
        return "Disconnected from PostgreSQL"

    def execute_query(self, query):
        """Execute PostgreSQL query"""
        if not self._connected:
            return "Error: Not connected to database"
        return f"Executing PostgreSQL query: {query}"

    @property
    def connection_string(self):
        """Return connection string"""
        return f"postgresql://{self.user}@{self.host}/{self.database}"


# Example 3: Payment Processing System
class PaymentProcessor(ABC):
    """Abstract payment processor interface"""

    @abstractmethod
    def validate_payment(self, amount):
        """Validate payment details"""
        pass

    @abstractmethod
    def process_payment(self, amount):
        """Process the payment"""
        pass

    @abstractmethod
    def refund(self, transaction_id, amount):
        """Process refund"""
        pass


class CreditCardProcessor(PaymentProcessor):
    """Credit card payment processor"""

    def __init__(self, card_number, cvv):
        """Initialize credit card processor"""
        self.card_number = card_number
        self.cvv = cvv

    def validate_payment(self, amount):
        """Validate credit card payment"""
        if amount <= 0:
            return False
        if len(self.card_number) != 16:
            return False
        return True

    def process_payment(self, amount):
        """Process credit card payment"""
        if self.validate_payment(amount):
            return f"Processing ${amount} via Credit Card ending in {self.card_number[-4:]}"
        return "Payment validation failed"

    def refund(self, transaction_id, amount):
        """Process credit card refund"""
        return f"Refunding ${amount} to Credit Card (Transaction: {transaction_id})"


class PayPalProcessor(PaymentProcessor):
    """PayPal payment processor"""

    def __init__(self, email):
        """Initialize PayPal processor"""
        self.email = email

    def validate_payment(self, amount):
        """Validate PayPal payment"""
        if amount <= 0:
            return False
        if "@" not in self.email:
            return False
        return True

    def process_payment(self, amount):
        """Process PayPal payment"""
        if self.validate_payment(amount):
            return f"Processing ${amount} via PayPal account: {self.email}"
        return "Payment validation failed"

    def refund(self, transaction_id, amount):
        """Process PayPal refund"""
        return f"Refunding ${amount} to PayPal account {self.email} (Transaction: {transaction_id})"


class BitcoinProcessor(PaymentProcessor):
    """Bitcoin payment processor"""

    def __init__(self, wallet_address):
        """Initialize Bitcoin processor"""
        self.wallet_address = wallet_address

    def validate_payment(self, amount):
        """Validate Bitcoin payment"""
        if amount <= 0:
            return False
        if not self.wallet_address.startswith("bc1"):
            return False
        return True

    def process_payment(self, amount):
        """Process Bitcoin payment"""
        if self.validate_payment(amount):
            return f"Processing ${amount} via Bitcoin to wallet: {self.wallet_address[:10]}..."
        return "Payment validation failed"

    def refund(self, transaction_id, amount):
        """Process Bitcoin refund"""
        return f"Refunding ${amount} in Bitcoin (Transaction: {transaction_id})"


# Example 4: Shape Calculator with Abstract Methods
class GeometricShape(ABC):
    """Abstract geometric shape"""

    @abstractmethod
    def area(self):
        """Calculate area"""
        pass

    @abstractmethod
    def perimeter(self):
        """Calculate perimeter"""
        pass

    @abstractmethod
    def describe(self):
        """Describe the shape"""
        pass

    def display_info(self):
        """Display complete shape information"""
        return f"{self.describe()}\nArea: {self.area():.2f}\nPerimeter: {self.perimeter():.2f}"


class Square(GeometricShape):
    """Square implementation"""

    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2

    def perimeter(self):
        return 4 * self.side

    def describe(self):
        return f"Square with side {self.side}"


class Circle(GeometricShape):
    """Circle implementation"""

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius ** 2

    def perimeter(self):
        return 2 * 3.14159 * self.radius

    def describe(self):
        return f"Circle with radius {self.radius}"


# Demo Usage
if __name__ == "__main__":
    print("=" * 50)
    print("EXAMPLE 1: Abstract Animal Class")
    print("=" * 50)

    dog = Dog("Buddy", 5)
    bird = Bird("Tweety", 2)

    print(dog.make_sound())
    print(dog.move())
    print(dog.sleep())
    print()
    print(bird.make_sound())
    print(bird.move())
    print(bird.sleep())

    # This would raise an error:
    # animal = Animal("Generic", 1)  # TypeError: Can't instantiate abstract class

    print("\n" + "=" * 50)
    print("EXAMPLE 2: Database Abstraction")
    print("=" * 50)

    mysql = MySQLConnection("localhost", "mydb", "user", "pass")
    postgres = PostgreSQLConnection("localhost", "mydb", "user", "pass")

    for db in [mysql, postgres]:
        print(db.connect())
        print(db.execute_query("SELECT * FROM users"))
        print(db.disconnect())
        print()

    print("=" * 50)
    print("EXAMPLE 3: Payment Processing System")
    print("=" * 50)

    processors = [
        CreditCardProcessor("1234567890123456", "123"),
        PayPalProcessor("user@example.com"),
        BitcoinProcessor("bc1qxy2kgdygjrsqtzq2n0yrf2493p83kkfjhx0wlh")
    ]

    amount = 100.00
    for processor in processors:
        print(processor.process_payment(amount))
        print(processor.refund("TXN123", 50.00))
        print()

    print("=" * 50)
    print("EXAMPLE 4: Geometric Shapes")
    print("=" * 50)

    square = Square(5)
    circle = Circle(3)

    print(square.display_info())
    print("\n" + circle.display_info())
