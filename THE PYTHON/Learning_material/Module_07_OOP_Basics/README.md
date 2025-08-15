# Module 7: Object-Oriented Programming (OOP)

## 🎯 Learning Objectives

By the end of this module, you will:

-   Understand the principles of Object-Oriented Programming
-   Create and use classes and objects effectively
-   Implement inheritance, encapsulation, and polymorphism
-   Use special methods (magic methods) in Python
-   Design class hierarchies and relationships
-   Apply OOP best practices and design principles

## 📖 Theory

### What is Object-Oriented Programming?

OOP is a programming paradigm that organizes code around objects rather than functions. Objects combine data (attributes) and behavior (methods) into single units.

#### Key OOP Principles:

1. **Encapsulation**: Bundling data and methods together
2. **Inheritance**: Creating new classes based on existing ones
3. **Polymorphism**: Using a single interface for different types
4. **Abstraction**: Hiding complex implementation details

### Classes and Objects

#### Basic Class Definition

```python
class Dog:
    # Class attribute (shared by all instances)
    species = "Canis familiaris"

    # Constructor method
    def __init__(self, name, age, breed):
        # Instance attributes (unique to each instance)
        self.name = name
        self.age = age
        self.breed = breed

    # Instance method
    def bark(self):
        return f"{self.name} says Woof!"

    # Instance method with parameters
    def celebrate_birthday(self):
        self.age += 1
        return f"Happy Birthday {self.name}! Now {self.age} years old."

# Creating objects (instances)
dog1 = Dog("Buddy", 3, "Golden Retriever")
dog2 = Dog("Max", 5, "German Shepherd")

# Using objects
print(dog1.bark())                    # Buddy says Woof!
print(dog1.celebrate_birthday())      # Happy Birthday Buddy! Now 4 years old.
print(dog1.species)                   # Canis familiaris
```

#### The `self` Parameter

```python
class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        # self refers to the current instance
        return 3.14159 * self.radius ** 2

    def circumference(self):
        return 2 * 3.14159 * self.radius

circle1 = Circle(5)
circle2 = Circle(3)

print(circle1.area())        # Area of circle1
print(circle2.area())        # Area of circle2 (different instance)
```

### Instance vs Class Attributes and Methods

```python
class Student:
    # Class attribute (shared by all instances)
    school_name = "Python Academy"
    student_count = 0

    def __init__(self, name, grade):
        # Instance attributes (unique to each instance)
        self.name = name
        self.grade = grade
        # Increment class attribute
        Student.student_count += 1

    # Instance method
    def study(self, subject):
        return f"{self.name} is studying {subject}"

    # Class method (works with class, not instance)
    @classmethod
    def get_student_count(cls):
        return cls.student_count

    # Static method (doesn't need class or instance)
    @staticmethod
    def is_passing_grade(grade):
        return grade >= 60

# Usage
alice = Student("Alice", 85)
bob = Student("Bob", 92)

print(Student.get_student_count())      # 2
print(Student.is_passing_grade(75))     # True
print(alice.study("Math"))              # Alice is studying Math
```

### Inheritance

Inheritance allows creating new classes based on existing ones.

#### Basic Inheritance

```python
# Parent class (Base class)
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def speak(self):
        pass  # To be implemented by subclasses

    def sleep(self):
        return f"{self.name} is sleeping"

# Child class (Derived class)
class Dog(Animal):
    def __init__(self, name, age, breed):
        super().__init__(name, age)  # Call parent constructor
        self.breed = breed

    def speak(self):
        return f"{self.name} says Woof!"

    def fetch(self):
        return f"{self.name} is fetching the ball"

class Cat(Animal):
    def __init__(self, name, age, color):
        super().__init__(name, age)
        self.color = color

    def speak(self):
        return f"{self.name} says Meow!"

    def climb(self):
        return f"{self.name} is climbing"

# Usage
dog = Dog("Buddy", 3, "Labrador")
cat = Cat("Whiskers", 2, "Orange")

print(dog.speak())      # Buddy says Woof!
print(dog.sleep())      # Buddy is sleeping (inherited)
print(dog.fetch())      # Buddy is fetching the ball

print(cat.speak())      # Whiskers says Meow!
print(cat.climb())      # Whiskers is climbing
```

#### Multiple Inheritance

```python
class Flyable:
    def fly(self):
        return "Flying high!"

class Swimmable:
    def swim(self):
        return "Swimming gracefully!"

class Duck(Animal, Flyable, Swimmable):
    def speak(self):
        return f"{self.name} says Quack!"

duck = Duck("Donald", 2)
print(duck.speak())     # Donald says Quack!
print(duck.fly())       # Flying high!
print(duck.swim())      # Swimming gracefully!
```

### Encapsulation

Encapsulation controls access to class attributes and methods.

#### Public, Protected, and Private

```python
class BankAccount:
    def __init__(self, account_number, initial_balance):
        self.account_number = account_number      # Public
        self._balance = initial_balance           # Protected (convention)
        self.__pin = "1234"                      # Private (name mangling)

    # Public method
    def get_balance(self):
        return self._balance

    # Protected method (convention)
    def _validate_transaction(self, amount):
        return amount > 0 and amount <= self._balance

    # Private method
    def __verify_pin(self, pin):
        return pin == self.__pin

    def withdraw(self, amount, pin):
        if self.__verify_pin(pin) and self._validate_transaction(amount):
            self._balance -= amount
            return f"Withdrew ${amount}. New balance: ${self._balance}"
        return "Transaction failed"

account = BankAccount("12345", 1000)
print(account.get_balance())                    # 1000
print(account.withdraw(100, "1234"))            # Withdrew $100. New balance: $900
# print(account.__pin)                          # AttributeError
# print(account._BankAccount__pin)              # This would work (name mangling)
```

#### Properties

```python
class Temperature:
    def __init__(self, celsius=0):
        self._celsius = celsius

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Temperature cannot be below absolute zero")
        self._celsius = value

    @property
    def fahrenheit(self):
        return self._celsius * 9/5 + 32

    @fahrenheit.setter
    def fahrenheit(self, value):
        self.celsius = (value - 32) * 5/9

# Usage
temp = Temperature(25)
print(temp.celsius)        # 25
print(temp.fahrenheit)     # 77.0

temp.fahrenheit = 86
print(temp.celsius)        # 30.0
```

### Polymorphism

Polymorphism allows objects of different types to be used interchangeably.

```python
class Shape:
    def area(self):
        raise NotImplementedError("Subclass must implement")

    def perimeter(self):
        raise NotImplementedError("Subclass must implement")

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius ** 2

    def perimeter(self):
        return 2 * 3.14159 * self.radius

# Polymorphism in action
shapes = [
    Rectangle(5, 3),
    Circle(4),
    Rectangle(2, 8)
]

total_area = 0
for shape in shapes:
    # Same method call works for different types
    total_area += shape.area()
    print(f"Area: {shape.area()}")

print(f"Total area: {total_area}")
```

### Special Methods (Magic Methods)

Special methods allow objects to work with Python's built-in functions and operators.

```python
class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    # String representation
    def __str__(self):
        return f"{self.title} by {self.author}"

    def __repr__(self):
        return f"Book('{self.title}', '{self.author}', {self.pages})"

    # Comparison operators
    def __eq__(self, other):
        if isinstance(other, Book):
            return self.title == other.title and self.author == other.author
        return False

    def __lt__(self, other):
        return self.pages < other.pages

    # Length
    def __len__(self):
        return self.pages

    # Addition (combining books)
    def __add__(self, other):
        if isinstance(other, Book):
            return Book(
                f"{self.title} & {other.title}",
                f"{self.author} & {other.author}",
                self.pages + other.pages
            )
        return NotImplemented

# Usage
book1 = Book("1984", "George Orwell", 300)
book2 = Book("Animal Farm", "George Orwell", 200)

print(book1)                    # 1984 by George Orwell
print(len(book1))              # 300
print(book1 < book2)           # False
combined = book1 + book2
print(combined)                # 1984 & Animal Farm by George Orwell & George Orwell
```

### Abstract Classes

Abstract classes define interfaces that subclasses must implement.

```python
from abc import ABC, abstractmethod

class Vehicle(ABC):
    def __init__(self, make, model):
        self.make = make
        self.model = model

    @abstractmethod
    def start_engine(self):
        pass

    @abstractmethod
    def stop_engine(self):
        pass

    def honk(self):
        return "Beep beep!"

class Car(Vehicle):
    def start_engine(self):
        return "Car engine started with key"

    def stop_engine(self):
        return "Car engine stopped"

class Motorcycle(Vehicle):
    def start_engine(self):
        return "Motorcycle engine started with button"

    def stop_engine(self):
        return "Motorcycle engine stopped"

# Cannot instantiate abstract class
# vehicle = Vehicle("Generic", "Model")  # TypeError

car = Car("Toyota", "Camry")
print(car.start_engine())       # Car engine started with key
print(car.honk())              # Beep beep!
```

### Composition vs Inheritance

Sometimes composition is better than inheritance.

```python
# Composition example
class Engine:
    def __init__(self, horsepower):
        self.horsepower = horsepower

    def start(self):
        return f"Engine with {self.horsepower}HP started"

class GPS:
    def __init__(self):
        self.current_location = "Unknown"

    def navigate_to(self, destination):
        return f"Navigating from {self.current_location} to {destination}"

class Car:
    def __init__(self, make, model, horsepower):
        self.make = make
        self.model = model
        self.engine = Engine(horsepower)    # Composition
        self.gps = GPS()                    # Composition

    def start(self):
        return f"{self.make} {self.model}: {self.engine.start()}"

    def navigate(self, destination):
        return self.gps.navigate_to(destination)

car = Car("Honda", "Civic", 180)
print(car.start())                          # Honda Civic: Engine with 180HP started
print(car.navigate("Downtown"))             # Navigating from Unknown to Downtown
```

### Design Patterns

#### Singleton Pattern

```python
class DatabaseConnection:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.connected = False
        return cls._instance

    def connect(self):
        if not self.connected:
            self.connected = True
            return "Connected to database"
        return "Already connected"

# Usage
db1 = DatabaseConnection()
db2 = DatabaseConnection()
print(db1 is db2)              # True (same instance)
```

#### Factory Pattern

```python
class Animal:
    def speak(self):
        pass

class Dog(Animal):
    def speak(self):
        return "Woof!"

class Cat(Animal):
    def speak(self):
        return "Meow!"

class AnimalFactory:
    @staticmethod
    def create_animal(animal_type):
        if animal_type.lower() == "dog":
            return Dog()
        elif animal_type.lower() == "cat":
            return Cat()
        else:
            raise ValueError("Unknown animal type")

# Usage
factory = AnimalFactory()
dog = factory.create_animal("dog")
cat = factory.create_animal("cat")
print(dog.speak())             # Woof!
print(cat.speak())             # Meow!
```

### Best Practices

1. **Follow SOLID principles**:

    - Single Responsibility: One class, one purpose
    - Open/Closed: Open for extension, closed for modification
    - Liskov Substitution: Subclasses should be substitutable
    - Interface Segregation: Many specific interfaces over one general
    - Dependency Inversion: Depend on abstractions, not concretions

2. **Use composition over inheritance** when possible
3. **Keep classes focused** and cohesive
4. **Use descriptive names** for classes, methods, and attributes
5. **Document your classes** with docstrings
6. **Prefer properties** over direct attribute access when validation is needed

## 🔧 Practice Exercises

### Exercise 1: Library Management System

Create classes for books, members, and library operations.

### Exercise 2: Geometric Shapes

Implement a hierarchy of geometric shapes with area and perimeter calculations.

### Exercise 3: Employee Management

Build an employee management system with different employee types.

### Exercise 4: Game Characters

Create a role-playing game character system with different classes and abilities.

### Exercise 5: Vehicle Rental System

Design a vehicle rental system with different vehicle types and rental operations.

## 🎯 Mini Project: School Management System

Create a comprehensive school management system with:

1. Person base class with Student and Teacher subclasses
2. Course class with enrollment functionality
3. Grade management with different grading systems
4. Report generation capabilities
5. Proper encapsulation and validation
6. Abstract classes for common interfaces

## 📚 Key Concepts to Remember

-   Classes are blueprints, objects are instances
-   Use `__init__` for object initialization
-   `self` refers to the current instance
-   Inheritance creates "is-a" relationships
-   Composition creates "has-a" relationships
-   Encapsulation controls access to data
-   Polymorphism allows interface consistency
-   Special methods enable Python integration

## ✅ Module 7 Checklist

-   [ ] Can create and use classes and objects
-   [ ] Understand inheritance and polymorphism
-   [ ] Can implement proper encapsulation
-   [ ] Know when to use special methods
-   [ ] Understand composition vs inheritance
-   [ ] Can apply basic design patterns
-   [ ] Completed all exercises
-   [ ] Built the school management system

## 🚀 Next Steps

Continue to **Module 8: Modules, Packages & Standard Library** where you'll learn to organize code into reusable modules and leverage Python's extensive standard library.

---

_OOP Tip: Start with simple classes and gradually add complexity. Good object-oriented design often emerges through refactoring and experience!_
