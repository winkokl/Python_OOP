# Object-Oriented Programming (OOP) in Python

A comprehensive guide to Object-Oriented Programming concepts in Python with practical examples.

## Table of Contents

1. [Basic Classes and Objects](#1-basic-classes-and-objects)
2. [Inheritance](#2-inheritance)
3. [Encapsulation](#3-encapsulation)
4. [Polymorphism](#4-polymorphism)
5. [Abstraction](#5-abstraction)
6. [Running the Examples](#running-the-examples)

---

## 1. Basic Classes and Objects

**File:** `1_basic_class.py`

### Key Concepts Covered:
- Defining classes with `class` keyword
- Constructor method `__init__()`
- Instance attributes and methods
- Class attributes (shared across all instances)
- Property decorators (`@property`)
- Magic methods (`__str__`, `__repr__`)

### Examples:
- **Person Class**: Basic class with methods
- **BankAccount Class**: Class attributes and instance methods
- **Rectangle Class**: Using property decorators for computed values

### Run:
```bash
python 1_basic_class.py
```

---

## 2. Inheritance

**File:** `2_inheritance.py`

### Key Concepts Covered:
- Single inheritance
- Multi-level inheritance
- Multiple inheritance
- Method overriding
- `super()` function
- Method Resolution Order (MRO)

### Examples:
- **Animal → Dog/Cat**: Single inheritance with method overriding
- **Vehicle → Car → ElectricCar**: Multi-level inheritance
- **Duck (Animal + Flyable + Swimmable)**: Multiple inheritance
- **Diamond Problem**: MRO demonstration

### Run:
```bash
python 2_inheritance.py
```

---

## 3. Encapsulation

**File:** `3_encapsulation.py`

### Key Concepts Covered:
- Public attributes (no prefix)
- Protected attributes (`_attribute`)
- Private attributes (`__attribute`)
- Getter and setter methods
- Property decorators for validation
- Name mangling

### Examples:
- **BankAccount**: Public, protected, and private attributes
- **Employee**: Property decorators with validation
- **Temperature**: Conversion between units with properties
- **CreditCard**: Data hiding and masked display

### Run:
```bash
python 3_encapsulation.py
```

---

## 4. Polymorphism

**File:** `4_polymorphism.py`

### Key Concepts Covered:
- Method overriding
- Duck typing (polymorphism without inheritance)
- Operator overloading (magic methods)
- Polymorphic functions
- Common interface across different classes

### Examples:
- **Shape → Circle/Rectangle/Triangle**: Method overriding
- **Dog/Cat/Cow/Robot**: Duck typing with `speak()` method
- **Vector Class**: Operator overloading (+, -, *, ==)
- **Money Class**: Arithmetic operations with validation

### Run:
```bash
python 4_polymorphism.py
```

---

## 5. Abstraction

**File:** `5_abstraction.py`

### Key Concepts Covered:
- Abstract Base Classes (ABC)
- Abstract methods (`@abstractmethod`)
- Abstract properties
- Interface-like behavior
- Enforcing implementation in subclasses

### Examples:
- **Animal ABC**: Basic abstract class with concrete and abstract methods
- **DatabaseConnection**: Abstract properties and methods
- **PaymentProcessor**: Payment system with multiple implementations
- **GeometricShape**: Shape calculator with abstract interface

### Run:
```bash
python 5_abstraction.py
```

---

## The Four Pillars of OOP

### 1. Encapsulation
Bundling data and methods that work on that data within a class, and controlling access through public, protected, and private members.

**Benefits:**
- Data protection
- Better maintainability
- Flexibility in implementation

### 2. Inheritance
Mechanism where a new class derives properties and behaviors from an existing class.

**Benefits:**
- Code reusability
- Establishing relationships
- Extensibility

### 3. Polymorphism
Ability of objects to take multiple forms, allowing the same interface to be used for different data types.

**Benefits:**
- Flexibility
- Simplified code
- Easier maintenance

### 4. Abstraction
Hiding complex implementation details and showing only essential features.

**Benefits:**
- Reduced complexity
- Increased security
- Enhanced maintainability

---

## Running the Examples

### Run All Examples:
```bash
python 1_basic_class.py
python 2_inheritance.py
python 3_encapsulation.py
python 4_polymorphism.py
python 5_abstraction.py
```

### Requirements:
- Python 3.6 or higher
- No external dependencies required (uses only standard library)

---

## Key Python OOP Features

### Magic Methods (Dunder Methods)
Special methods with double underscores that provide functionality for operators and built-in functions:

- `__init__()`: Constructor
- `__str__()`: String representation (informal)
- `__repr__()`: String representation (official)
- `__add__()`: Addition operator (+)
- `__eq__()`: Equality operator (==)
- `__lt__()`, `__gt__()`: Comparison operators
- `__len__()`: Length function

### Property Decorators
```python
@property
def attribute(self):
    return self._attribute

@attribute.setter
def attribute(self, value):
    self._attribute = value
```

### Access Modifiers
- **Public**: `attribute` - Accessible everywhere
- **Protected**: `_attribute` - Convention, should not be accessed outside class
- **Private**: `__attribute` - Name mangled, harder to access outside class

### Abstract Base Classes
```python
from abc import ABC, abstractmethod

class MyAbstractClass(ABC):
    @abstractmethod
    def my_method(self):
        pass
```

---

## Best Practices

1. Use meaningful class and method names
2. Follow the Single Responsibility Principle
3. Prefer composition over inheritance when appropriate
4. Use abstract classes to define interfaces
5. Implement proper encapsulation
6. Use property decorators for validation
7. Document your classes with docstrings
8. Follow PEP 8 style guidelines

---

## Additional Resources

- [Python Official Documentation](https://docs.python.org/3/tutorial/classes.html)
- [PEP 8 - Style Guide for Python Code](https://www.python.org/dev/peps/pep-0008/)
- [Real Python OOP Tutorial](https://realpython.com/python3-object-oriented-programming/)

---

## Summary

This repository provides a comprehensive introduction to OOP in Python, covering:
- Class and object fundamentals
- All four pillars of OOP
- Practical, runnable examples
- Best practices and patterns

Each file is self-contained with detailed comments and can be run independently to see the concepts in action.
