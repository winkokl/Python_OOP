"""
Basic Class and Object Examples in Python
==========================================
This file demonstrates fundamental OOP concepts:
- Defining classes
- Creating objects (instances)
- Instance attributes and methods
- Class attributes
- Constructor (__init__)
"""


# Example 1: Simple Class with Constructor
class Person:
    """Represents a person with name and age"""

    def __init__(self, name, age):
        """Constructor to initialize person attributes"""
        self.name = name
        self.age = age

    def introduce(self):
        """Method to introduce the person"""
        return f"Hi, I'm {self.name} and I'm {self.age} years old."

    def celebrate_birthday(self):
        """Increment age by 1"""
        self.age += 1
        return f"Happy birthday {self.name}! You are now {self.age}!"


# Example 2: Class with Class Attributes
class BankAccount:
    """Represents a bank account"""

    # Class attribute (shared by all instances)
    interest_rate = 0.05
    total_accounts = 0

    def __init__(self, account_holder, balance=0):
        """Initialize bank account"""
        self.account_holder = account_holder
        self.balance = balance
        BankAccount.total_accounts += 1

    def deposit(self, amount):
        """Deposit money into account"""
        if amount > 0:
            self.balance += amount
            return f"Deposited ${amount}. New balance: ${self.balance}"
        return "Invalid deposit amount"

    def withdraw(self, amount):
        """Withdraw money from account"""
        if 0 < amount <= self.balance:
            self.balance -= amount
            return f"Withdrew ${amount}. New balance: ${self.balance}"
        return "Insufficient funds or invalid amount"

    def apply_interest(self):
        """Apply interest to the balance"""
        interest = self.balance * BankAccount.interest_rate
        self.balance += interest
        return f"Interest applied: ${interest:.2f}. New balance: ${self.balance:.2f}"

    def __str__(self):
        """String representation of the account"""
        return f"Account({self.account_holder}: ${self.balance})"


# Example 3: Class with Properties
class Rectangle:
    """Represents a rectangle with width and height"""

    def __init__(self, width, height):
        """Initialize rectangle dimensions"""
        self._width = width
        self._height = height

    @property
    def width(self):
        """Getter for width"""
        return self._width

    @width.setter
    def width(self, value):
        """Setter for width with validation"""
        if value > 0:
            self._width = value
        else:
            raise ValueError("Width must be positive")

    @property
    def height(self):
        """Getter for height"""
        return self._height

    @height.setter
    def height(self, value):
        """Setter for height with validation"""
        if value > 0:
            self._height = value
        else:
            raise ValueError("Height must be positive")

    @property
    def area(self):
        """Calculate area (read-only property)"""
        return self._width * self._height

    @property
    def perimeter(self):
        """Calculate perimeter (read-only property)"""
        return 2 * (self._width + self._height)

    def __str__(self):
        """String representation"""
        return f"Rectangle({self._width}x{self._height})"


# Demo Usage
if __name__ == "__main__":
    print("=" * 50)
    print("EXAMPLE 1: Person Class")
    print("=" * 50)

    # Creating objects
    person1 = Person("Alice", 25)
    person2 = Person("Bob", 30)

    print(person1.introduce())
    print(person2.introduce())
    print(person1.celebrate_birthday())

    print("\n" + "=" * 50)
    print("EXAMPLE 2: BankAccount Class")
    print("=" * 50)

    # Creating bank accounts
    account1 = BankAccount("Alice", 1000)
    account2 = BankAccount("Bob", 500)

    print(f"Total accounts created: {BankAccount.total_accounts}")
    print(account1)
    print(account1.deposit(500))
    print(account1.withdraw(200))
    print(account1.apply_interest())

    print("\n" + "=" * 50)
    print("EXAMPLE 3: Rectangle Class (Properties)")
    print("=" * 50)

    rect = Rectangle(10, 5)
    print(f"Rectangle: {rect}")
    print(f"Area: {rect.area}")
    print(f"Perimeter: {rect.perimeter}")

    # Modifying dimensions
    rect.width = 15
    print(f"After width change: {rect}")
    print(f"New area: {rect.area}")
