# Module 9: Advanced OOP & Design Patterns

## 🎯 Learning Objectives

By the end of this module, you will:

-   Master advanced OOP concepts like metaclasses and descriptors
-   Implement classic design patterns (Singleton, Factory, Observer, etc.)
-   Understand SOLID principles in depth
-   Use advanced inheritance techniques
-   Apply composition and delegation patterns
-   Design robust, maintainable object-oriented systems

## 📖 Theory

### Advanced OOP Concepts

#### 1. Metaclasses - Classes that Create Classes

Metaclasses are "classes whose instances are classes themselves." They control how classes are created.

```python
# Basic metaclass example
class SingletonMeta(type):
    _instances = {}
    
    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]

class Database(metaclass=SingletonMeta):
    def __init__(self):
        self.connection = "Connected to DB"

# Usage
db1 = Database()
db2 = Database()
print(db1 is db2)  # True - same instance
```

#### 2. Descriptors - Attribute Access Control

Descriptors define how attribute access is handled for classes.

```python
class ValidatedAttribute:
    def __init__(self, validation_func, name=None):
        self.validation_func = validation_func
        self.name = name
    
    def __set_name__(self, owner, name):
        self.name = name
        self.private_name = '_' + name
    
    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        return getattr(obj, self.private_name)
    
    def __set__(self, obj, value):
        if not self.validation_func(value):
            raise ValueError(f"Invalid value for {self.name}: {value}")
        setattr(obj, self.private_name, value)

# Usage
class Person:
    age = ValidatedAttribute(lambda x: isinstance(x, int) and 0 <= x <= 150)
    name = ValidatedAttribute(lambda x: isinstance(x, str) and len(x) > 0)
    
    def __init__(self, name, age):
        self.name = name
        self.age = age
```

#### 3. Method Resolution Order (MRO)

Understanding how Python resolves method calls in multiple inheritance.

```python
class A:
    def method(self):
        print("A.method")

class B(A):
    def method(self):
        print("B.method")
        super().method()

class C(A):
    def method(self):
        print("C.method")
        super().method()

class D(B, C):
    def method(self):
        print("D.method")
        super().method()

# Check MRO
print(D.__mro__)  # Shows the method resolution order
d = D()
d.method()
```

#### 4. Abstract Base Classes

Define interfaces that subclasses must implement.

```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
    
    @abstractmethod
    def perimeter(self):
        pass
    
    @classmethod
    @abstractmethod
    def from_string(cls, shape_str):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)
    
    @classmethod
    def from_string(cls, shape_str):
        # Parse "Rectangle(5,3)"
        dimensions = shape_str.strip("Rectangle()").split(",")
        return cls(int(dimensions[0]), int(dimensions[1]))
```

### Design Patterns

#### 1. Creational Patterns

**Singleton Pattern** - Ensure only one instance exists

```python
class Singleton:
    _instance = None
    _initialized = False
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        if not self._initialized:
            self.value = "Singleton Instance"
            self._initialized = True
```

**Factory Pattern** - Create objects without specifying exact classes

```python
from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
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
        animals = {
            'dog': Dog,
            'cat': Cat
        }
        animal_class = animals.get(animal_type.lower())
        if animal_class:
            return animal_class()
        raise ValueError(f"Unknown animal type: {animal_type}")

# Usage
factory = AnimalFactory()
dog = factory.create_animal('dog')
print(dog.speak())  # Woof!
```

**Builder Pattern** - Construct complex objects step by step

```python
class Computer:
    def __init__(self):
        self.cpu = None
        self.memory = None
        self.storage = None
        self.graphics = None
    
    def __str__(self):
        return f"Computer(CPU: {self.cpu}, RAM: {self.memory}, Storage: {self.storage}, GPU: {self.graphics})"

class ComputerBuilder:
    def __init__(self):
        self.computer = Computer()
    
    def set_cpu(self, cpu):
        self.computer.cpu = cpu
        return self
    
    def set_memory(self, memory):
        self.computer.memory = memory
        return self
    
    def set_storage(self, storage):
        self.computer.storage = storage
        return self
    
    def set_graphics(self, graphics):
        self.computer.graphics = graphics
        return self
    
    def build(self):
        return self.computer

# Usage
computer = (ComputerBuilder()
           .set_cpu("Intel i7")
           .set_memory("16GB")
           .set_storage("1TB SSD")
           .set_graphics("RTX 3080")
           .build())
```

#### 2. Structural Patterns

**Adapter Pattern** - Allow incompatible interfaces to work together

```python
class EuropeanSocketInterface:
    def voltage(self):
        return 230
    
    def live(self):
        return 1
    
    def neutral(self):
        return -1
    
    def earth(self):
        return 0

class AmericanKettle:
    def __init__(self, power):
        self.power = power
    
    def boil(self):
        if self.power.voltage() > 120:
            print("Kettle on fire!")
        else:
            print("Coffee time!")

class Adapter:
    def __init__(self, socket):
        self.socket = socket
    
    def voltage(self):
        return 110  # Convert from 230V to 110V
    
    def live(self):
        return self.socket.live()
    
    def neutral(self):
        return self.socket.neutral()

# Usage
socket = EuropeanSocketInterface()
adapter = Adapter(socket)
kettle = AmericanKettle(adapter)
kettle.boil()  # Coffee time!
```

**Decorator Pattern** - Add behavior to objects dynamically

```python
from abc import ABC, abstractmethod

class Coffee(ABC):
    @abstractmethod
    def cost(self):
        pass
    
    @abstractmethod
    def description(self):
        pass

class SimpleCoffee(Coffee):
    def cost(self):
        return 5
    
    def description(self):
        return "Simple coffee"

class CoffeeDecorator(Coffee):
    def __init__(self, coffee):
        self.coffee = coffee
    
    def cost(self):
        return self.coffee.cost()
    
    def description(self):
        return self.coffee.description()

class MilkDecorator(CoffeeDecorator):
    def cost(self):
        return self.coffee.cost() + 2
    
    def description(self):
        return self.coffee.description() + ", milk"

class SugarDecorator(CoffeeDecorator):
    def cost(self):
        return self.coffee.cost() + 1
    
    def description(self):
        return self.coffee.description() + ", sugar"

# Usage
coffee = SimpleCoffee()
coffee = MilkDecorator(coffee)
coffee = SugarDecorator(coffee)
print(f"{coffee.description()} - ${coffee.cost()}")  # Simple coffee, milk, sugar - $8
```

#### 3. Behavioral Patterns

**Observer Pattern** - Notify multiple objects about state changes

```python
from abc import ABC, abstractmethod

class Observer(ABC):
    @abstractmethod
    def update(self, subject):
        pass

class Subject:
    def __init__(self):
        self._observers = []
        self._state = None
    
    def attach(self, observer):
        self._observers.append(observer)
    
    def detach(self, observer):
        self._observers.remove(observer)
    
    def notify(self):
        for observer in self._observers:
            observer.update(self)
    
    @property
    def state(self):
        return self._state
    
    @state.setter
    def state(self, value):
        self._state = value
        self.notify()

class ConcreteObserver(Observer):
    def __init__(self, name):
        self.name = name
    
    def update(self, subject):
        print(f"{self.name} notified: Subject state is now {subject.state}")

# Usage
subject = Subject()
observer1 = ConcreteObserver("Observer 1")
observer2 = ConcreteObserver("Observer 2")

subject.attach(observer1)
subject.attach(observer2)

subject.state = "Ready"  # Both observers get notified
```

**Strategy Pattern** - Define family of algorithms and make them interchangeable

```python
from abc import ABC, abstractmethod

class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class CreditCardPayment(PaymentStrategy):
    def __init__(self, card_number):
        self.card_number = card_number
    
    def pay(self, amount):
        print(f"Paid ${amount} using Credit Card ending in {self.card_number[-4:]}")

class PayPalPayment(PaymentStrategy):
    def __init__(self, email):
        self.email = email
    
    def pay(self, amount):
        print(f"Paid ${amount} using PayPal account {self.email}")

class ShoppingCart:
    def __init__(self):
        self.items = []
        self.payment_strategy = None
    
    def add_item(self, item, price):
        self.items.append((item, price))
    
    def set_payment_strategy(self, strategy):
        self.payment_strategy = strategy
    
    def checkout(self):
        total = sum(price for _, price in self.items)
        self.payment_strategy.pay(total)

# Usage
cart = ShoppingCart()
cart.add_item("Laptop", 999)
cart.add_item("Mouse", 25)

# Pay with credit card
cart.set_payment_strategy(CreditCardPayment("1234567890123456"))
cart.checkout()

# Change payment method
cart.set_payment_strategy(PayPalPayment("user@example.com"))
cart.checkout()
```

### SOLID Principles

#### 1. Single Responsibility Principle (SRP)
A class should have only one reason to change.

```python
# Bad - Multiple responsibilities
class EmailService:
    def send_email(self, message, recipient):
        # Send email logic
        pass
    
    def log_email(self, message):
        # Logging logic
        pass
    
    def validate_email(self, email):
        # Validation logic
        pass

# Good - Separate responsibilities
class EmailSender:
    def send(self, message, recipient):
        # Only responsible for sending emails
        pass

class EmailValidator:
    def validate(self, email):
        # Only responsible for validation
        pass

class EmailLogger:
    def log(self, message):
        # Only responsible for logging
        pass
```

#### 2. Open/Closed Principle (OCP)
Classes should be open for extension but closed for modification.

```python
from abc import ABC, abstractmethod

# Good - Open for extension, closed for modification
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return 3.14159 * self.radius ** 2

class AreaCalculator:
    def total_area(self, shapes):
        return sum(shape.area() for shape in shapes)

# Adding new shapes doesn't require modifying existing code
class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height
    
    def area(self):
        return 0.5 * self.base * self.height
```

#### 3. Liskov Substitution Principle (LSP)
Objects of a superclass should be replaceable with objects of its subclasses.

```python
class Bird(ABC):
    @abstractmethod
    def eat(self):
        pass

class FlyingBird(Bird):
    @abstractmethod
    def fly(self):
        pass

class Sparrow(FlyingBird):
    def eat(self):
        print("Sparrow eating seeds")
    
    def fly(self):
        print("Sparrow flying")

class Penguin(Bird):  # Penguin can't fly, so it doesn't inherit from FlyingBird
    def eat(self):
        print("Penguin eating fish")

# This works because Penguin properly substitutes Bird
def feed_bird(bird: Bird):
    bird.eat()

sparrow = Sparrow()
penguin = Penguin()
feed_bird(sparrow)  # Works
feed_bird(penguin)  # Also works
```

## 💻 Hands-On Examples

### Example 1: Plugin System with Factory Pattern

```python
from abc import ABC, abstractmethod
import importlib

class DataProcessor(ABC):
    @abstractmethod
    def process(self, data):
        pass

class CSVProcessor(DataProcessor):
    def process(self, data):
        return f"Processing CSV data: {data}"

class JSONProcessor(DataProcessor):
    def process(self, data):
        return f"Processing JSON data: {data}"

class ProcessorFactory:
    _processors = {
        'csv': CSVProcessor,
        'json': JSONProcessor
    }
    
    @classmethod
    def register_processor(cls, name, processor_class):
        cls._processors[name] = processor_class
    
    @classmethod
    def create_processor(cls, processor_type):
        processor_class = cls._processors.get(processor_type)
        if processor_class:
            return processor_class()
        raise ValueError(f"Unknown processor type: {processor_type}")

# Usage
factory = ProcessorFactory()
csv_processor = factory.create_processor('csv')
print(csv_processor.process("sample,data,here"))
```

### Example 2: Event System with Observer Pattern

```python
class EventManager:
    def __init__(self):
        self._listeners = {}
    
    def subscribe(self, event_type, listener):
        if event_type not in self._listeners:
            self._listeners[event_type] = []
        self._listeners[event_type].append(listener)
    
    def unsubscribe(self, event_type, listener):
        if event_type in self._listeners:
            self._listeners[event_type].remove(listener)
    
    def notify(self, event_type, data=None):
        if event_type in self._listeners:
            for listener in self._listeners[event_type]:
                listener(data)

class GameCharacter:
    def __init__(self, name, event_manager):
        self.name = name
        self.health = 100
        self.event_manager = event_manager
        
        # Subscribe to health events
        self.event_manager.subscribe('damage_taken', self.on_damage)
        self.event_manager.subscribe('health_restored', self.on_heal)
    
    def take_damage(self, amount):
        self.health -= amount
        self.event_manager.notify('damage_taken', {'character': self.name, 'damage': amount})
    
    def heal(self, amount):
        self.health += amount
        self.event_manager.notify('health_restored', {'character': self.name, 'healing': amount})
    
    def on_damage(self, data):
        if data['character'] == self.name:
            print(f"{self.name} took {data['damage']} damage! Health: {self.health}")
    
    def on_heal(self, data):
        if data['character'] == self.name:
            print(f"{self.name} restored {data['healing']} health! Health: {self.health}")

# Usage
event_manager = EventManager()
player = GameCharacter("Hero", event_manager)

player.take_damage(20)  # Hero took 20 damage! Health: 80
player.heal(10)         # Hero restored 10 health! Health: 90
```

## 🏋️ Practice Exercises

### Exercise 1: Custom Descriptor
Create a descriptor that validates and formats phone numbers.

```python
class PhoneNumber:
    """
    Create a descriptor that:
    1. Validates phone numbers (10 digits)
    2. Formats them as (XXX) XXX-XXXX
    3. Stores the original value internally
    """
    # Your implementation here
    pass
```

### Exercise 2: Command Pattern Implementation
Implement a simple text editor with undo/redo functionality using the Command pattern.

### Exercise 3: Composite Pattern
Create a file system hierarchy using the Composite pattern (files and folders).

### Exercise 4: State Pattern
Implement a simple state machine for a traffic light system.

## 🎯 Mini Projects

### Project 1: Configuration Management System
Build a system that:
- Uses Factory pattern for different config formats (JSON, YAML, INI)
- Implements Observer pattern for config change notifications
- Uses Singleton pattern for global config access

### Project 2: Game Engine Architecture
Design a simple game engine with:
- Component system using Composition
- Event system using Observer pattern
- Resource loading using Factory pattern
- State management using State pattern

### Project 3: Plugin-Based Application
Create an extensible application that:
- Loads plugins dynamically
- Uses Abstract Factory for plugin creation
- Implements plugin lifecycle management
- Provides plugin communication through events

## 🔍 Common Pitfalls

1. **Overusing Patterns**: Don't force patterns where simple solutions work
2. **Multiple Inheritance Complexity**: Be careful with diamond problem
3. **Metaclass Confusion**: Use metaclasses sparingly
4. **Descriptor Complexity**: Keep descriptors simple and focused

## 📚 Additional Resources

- "Design Patterns: Elements of Reusable Object-Oriented Software" by Gang of Four
- "Clean Code" by Robert C. Martin
- "Effective Python" by Brett Slatkin
- Python's official documentation on data model and metaclasses

---

_This module prepares you for advanced software architecture and design patterns used in enterprise applications._
