"""
Encapsulation in Python
========================
This file demonstrates:
- Public attributes and methods
- Protected attributes (_attribute)
- Private attributes (__attribute)
- Getter and setter methods
- Property decorators
- Name mangling
"""


# Example 1: Public, Protected, and Private Attributes
class BankAccount:
    """Demonstrates different access levels"""

    def __init__(self, account_number, balance, pin):
        """Initialize account with different access levels"""
        self.account_number = account_number  # Public attribute
        self._balance = balance              # Protected attribute (convention)
        self.__pin = pin                     # Private attribute (name mangled)

    def get_balance(self):
        """Public method to access protected balance"""
        return self._balance

    def deposit(self, amount):
        """Public method to modify balance"""
        if amount > 0:
            self._balance += amount
            return f"Deposited ${amount}. New balance: ${self._balance}"
        return "Invalid amount"

    def withdraw(self, amount, pin):
        """Withdraw with PIN verification"""
        if not self.__verify_pin(pin):
            return "Invalid PIN!"

        if 0 < amount <= self._balance:
            self._balance -= amount
            return f"Withdrew ${amount}. New balance: ${self._balance}"
        return "Insufficient funds"

    def __verify_pin(self, pin):
        """Private method - cannot be accessed directly"""
        return pin == self.__pin

    def change_pin(self, old_pin, new_pin):
        """Change PIN with verification"""
        if self.__verify_pin(old_pin):
            self.__pin = new_pin
            return "PIN changed successfully"
        return "Invalid old PIN"


# Example 2: Using Property Decorators
class Employee:
    """Employee class with property decorators"""

    def __init__(self, name, salary):
        """Initialize employee"""
        self._name = name
        self._salary = salary

    @property
    def name(self):
        """Getter for name"""
        return self._name

    @name.setter
    def name(self, value):
        """Setter for name with validation"""
        if isinstance(value, str) and value.strip():
            self._name = value
        else:
            raise ValueError("Name must be a non-empty string")

    @property
    def salary(self):
        """Getter for salary"""
        return self._salary

    @salary.setter
    def salary(self, value):
        """Setter for salary with validation"""
        if value >= 0:
            self._salary = value
        else:
            raise ValueError("Salary cannot be negative")

    @property
    def annual_salary(self):
        """Computed property (read-only)"""
        return self._salary * 12

    def give_raise(self, percentage):
        """Give raise by percentage"""
        if percentage > 0:
            self._salary += self._salary * (percentage / 100)
            return f"Salary raised to ${self._salary:.2f}"
        return "Invalid percentage"

    def __str__(self):
        """String representation"""
        return f"Employee({self._name}, ${self._salary}/month)"


# Example 3: Advanced Encapsulation with Validation
class Temperature:
    """Temperature class with conversion and validation"""

    def __init__(self, celsius=0):
        """Initialize temperature in celsius"""
        self.__celsius = 0  # Private attribute
        self.celsius = celsius  # Use setter for validation

    @property
    def celsius(self):
        """Get temperature in Celsius"""
        return self.__celsius

    @celsius.setter
    def celsius(self, value):
        """Set temperature in Celsius with validation"""
        if value < -273.15:
            raise ValueError("Temperature below absolute zero is not possible")
        self.__celsius = value

    @property
    def fahrenheit(self):
        """Get temperature in Fahrenheit"""
        return (self.__celsius * 9/5) + 32

    @fahrenheit.setter
    def fahrenheit(self, value):
        """Set temperature using Fahrenheit"""
        celsius = (value - 32) * 5/9
        if celsius < -273.15:
            raise ValueError("Temperature below absolute zero is not possible")
        self.__celsius = celsius

    @property
    def kelvin(self):
        """Get temperature in Kelvin"""
        return self.__celsius + 273.15

    @kelvin.setter
    def kelvin(self, value):
        """Set temperature using Kelvin"""
        if value < 0:
            raise ValueError("Temperature in Kelvin cannot be negative")
        self.__celsius = value - 273.15

    def __str__(self):
        """String representation"""
        return f"{self.__celsius:.2f}°C / {self.fahrenheit:.2f}°F / {self.kelvin:.2f}K"


# Example 4: Encapsulation with Data Hiding
class CreditCard:
    """Credit card with hidden card number"""

    def __init__(self, card_number, holder_name, cvv):
        """Initialize credit card"""
        self.__card_number = card_number  # Private
        self.__cvv = cvv                  # Private
        self.holder_name = holder_name    # Public

    @property
    def masked_card_number(self):
        """Return masked card number (last 4 digits visible)"""
        return f"****-****-****-{self.__card_number[-4:]}"

    def verify_payment(self, cvv):
        """Verify payment with CVV"""
        if cvv == self.__cvv:
            return f"Payment authorized for card {self.masked_card_number}"
        return "Payment declined: Invalid CVV"

    def __str__(self):
        """String representation with hidden details"""
        return f"CreditCard({self.masked_card_number}, {self.holder_name})"


# Demo Usage
if __name__ == "__main__":
    print("=" * 50)
    print("EXAMPLE 1: Access Levels (Public/Protected/Private)")
    print("=" * 50)

    account = BankAccount("123456", 1000, "1234")
    print(f"Account number (public): {account.account_number}")
    print(f"Balance via getter: ${account.get_balance()}")
    print(account.deposit(500))
    print(account.withdraw(200, "1234"))
    print(account.withdraw(200, "0000"))  # Wrong PIN

    # Attempting to access private attribute (name mangling)
    try:
        print(account.__pin)  # This will fail
    except AttributeError as e:
        print(f"Cannot access private attribute: {e}")

    # Name mangling - can still access but shouldn't
    print(f"Accessing via name mangling: {account._BankAccount__pin}")

    print("\n" + "=" * 50)
    print("EXAMPLE 2: Property Decorators")
    print("=" * 50)

    emp = Employee("Alice Johnson", 5000)
    print(emp)
    print(f"Annual salary: ${emp.annual_salary}")

    # Using property setters
    emp.salary = 5500
    print(f"After raise: {emp}")

    try:
        emp.salary = -100  # This will raise ValueError
    except ValueError as e:
        print(f"Validation error: {e}")

    print("\n" + "=" * 50)
    print("EXAMPLE 3: Temperature Conversion")
    print("=" * 50)

    temp = Temperature(25)
    print(f"Initial: {temp}")

    temp.fahrenheit = 98.6
    print(f"After setting Fahrenheit: {temp}")

    temp.kelvin = 300
    print(f"After setting Kelvin: {temp}")

    try:
        temp.celsius = -300  # Below absolute zero
    except ValueError as e:
        print(f"Validation error: {e}")

    print("\n" + "=" * 50)
    print("EXAMPLE 4: Data Hiding (Credit Card)")
    print("=" * 50)

    card = CreditCard("1234567812345678", "John Doe", "123")
    print(card)
    print(f"Masked number: {card.masked_card_number}")
    print(card.verify_payment("123"))
    print(card.verify_payment("999"))
