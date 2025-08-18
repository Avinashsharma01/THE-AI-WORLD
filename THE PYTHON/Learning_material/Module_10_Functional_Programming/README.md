# Module 10: Functional Programming & Decorators

## 🎯 Learning Objectives

By the end of this module, you will:

-   Understand functional programming principles
-   Master higher-order functions and closures
-   Create and use decorators effectively
-   Work with lambda functions and functional tools
-   Apply map, filter, reduce, and comprehensions
-   Understand immutability and pure functions

## 📖 Theory

### Functional Programming Fundamentals

Functional programming is a programming paradigm that treats computation as the evaluation of mathematical functions and avoids changing state and mutable data.

#### Core Principles:

1. **Pure Functions**: Functions that always return the same output for the same input
2. **Immutability**: Data structures that cannot be changed after creation
3. **First-Class Functions**: Functions can be assigned to variables, passed as arguments
4. **Higher-Order Functions**: Functions that take other functions as parameters

### Pure Functions and Immutability

```python
# Pure function - no side effects
def add(a, b):
    return a + b

# Impure function - has side effects
counter = 0
def increment():
    global counter
    counter += 1
    return counter

# Working with immutable data
from collections import namedtuple

Point = namedtuple('Point', ['x', 'y'])
p1 = Point(1, 2)
p2 = Point(p1.x + 1, p1.y + 1)  # Create new point instead of modifying

# Immutable operations on lists
original = [1, 2, 3]
new_list = original + [4]  # Creates new list
doubled = [x * 2 for x in original]  # Creates new list
```

### Higher-Order Functions

Functions that operate on other functions, either by taking them as arguments or by returning them.

```python
# Function that takes another function as argument
def apply_operation(numbers, operation):
    return [operation(x) for x in numbers]

def square(x):
    return x ** 2

def cube(x):
    return x ** 3

numbers = [1, 2, 3, 4, 5]
squared = apply_operation(numbers, square)
cubed = apply_operation(numbers, cube)

# Function that returns another function
def make_multiplier(factor):
    def multiplier(x):
        return x * factor
    return multiplier

double = make_multiplier(2)
triple = make_multiplier(3)

print(double(5))  # 10
print(triple(5))  # 15
```

### Lambda Functions

Anonymous functions defined using the `lambda` keyword.

```python
# Basic lambda syntax
square = lambda x: x ** 2
add = lambda a, b: a + b

# Using lambdas with higher-order functions
numbers = [1, 2, 3, 4, 5]

# With map
squared = list(map(lambda x: x ** 2, numbers))

# With filter
evens = list(filter(lambda x: x % 2 == 0, numbers))

# With sorted
students = [('Alice', 85), ('Bob', 90), ('Charlie', 78)]
sorted_by_grade = sorted(students, key=lambda student: student[1])

# Complex lambda with conditional
grade_status = lambda score: "Pass" if score >= 60 else "Fail"
```

### Closures

Functions that capture variables from their enclosing scope.

```python
def make_counter(start=0):
    count = start
    
    def counter():
        nonlocal count
        count += 1
        return count
    
    return counter

# Each counter has its own closure
counter1 = make_counter()
counter2 = make_counter(10)

print(counter1())  # 1
print(counter1())  # 2
print(counter2())  # 11
print(counter1())  # 3

# Practical closure example - configuration
def make_validator(min_length, max_length):
    def validate(text):
        return min_length <= len(text) <= max_length
    return validate

username_validator = make_validator(3, 20)
password_validator = make_validator(8, 50)

print(username_validator("bob"))      # False
print(password_validator("secret123")) # True
```

## Decorators

Decorators are a powerful feature that allows you to modify or enhance functions without changing their code.

### Basic Decorator Syntax

```python
# Simple decorator
def my_decorator(func):
    def wrapper():
        print("Before function call")
        result = func()
        print("After function call")
        return result
    return wrapper

@my_decorator
def say_hello():
    print("Hello!")

# Equivalent to: say_hello = my_decorator(say_hello)
say_hello()
```

### Decorators with Arguments

```python
# Decorator that handles function arguments
def log_calls(func):
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with args: {args}, kwargs: {kwargs}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned: {result}")
        return result
    return wrapper

@log_calls
def add(a, b):
    return a + b

@log_calls
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

add(5, 3)
greet("Alice", greeting="Hi")
```

### Preserving Function Metadata

```python
from functools import wraps

def better_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        """Wrapper function"""
        print(f"Executing {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

@better_decorator
def calculate_sum(a, b):
    """Calculate the sum of two numbers."""
    return a + b

print(calculate_sum.__name__)  # calculate_sum (not wrapper)
print(calculate_sum.__doc__)   # Calculate the sum of two numbers.
```

### Parameterized Decorators

```python
def retry(max_attempts=3, delay=1):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            import time
            import random
            
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts - 1:
                        raise e
                    print(f"Attempt {attempt + 1} failed: {e}")
                    time.sleep(delay)
            return None
        return wrapper
    return decorator

@retry(max_attempts=3, delay=0.5)
def unreliable_network_call():
    import random
    if random.random() < 0.7:
        raise ConnectionError("Network error")
    return "Success!"

# Usage
try:
    result = unreliable_network_call()
    print(result)
except ConnectionError as e:
    print(f"Failed after all attempts: {e}")
```

### Class-Based Decorators

```python
class CountCalls:
    def __init__(self, func):
        self.func = func
        self.count = 0
        # Copy function metadata
        self.__name__ = func.__name__
        self.__doc__ = func.__doc__
    
    def __call__(self, *args, **kwargs):
        self.count += 1
        print(f"{self.func.__name__} has been called {self.count} times")
        return self.func(*args, **kwargs)

@CountCalls
def say_hello(name):
    print(f"Hello, {name}!")

say_hello("Alice")  # say_hello has been called 1 times
say_hello("Bob")    # say_hello has been called 2 times
```

### Built-in Decorators

```python
class Calculator:
    def __init__(self, value):
        self._value = value
    
    @property
    def value(self):
        """Getter for value"""
        return self._value
    
    @value.setter
    def value(self, new_value):
        """Setter for value with validation"""
        if not isinstance(new_value, (int, float)):
            raise TypeError("Value must be a number")
        self._value = new_value
    
    @staticmethod
    def add(a, b):
        """Static method - doesn't need instance"""
        return a + b
    
    @classmethod
    def create_zero(cls):
        """Class method - creates instance with value 0"""
        return cls(0)
    
    def __repr__(self):
        return f"Calculator({self.value})"

# Usage
calc = Calculator(10)
print(calc.value)  # 10

calc.value = 20    # Uses setter
print(calc.value)  # 20

print(Calculator.add(5, 3))  # 8 - static method

zero_calc = Calculator.create_zero()  # Class method
print(zero_calc)  # Calculator(0)
```

## Functional Tools

### map(), filter(), reduce()

```python
from functools import reduce

numbers = [1, 2, 3, 4, 5]

# map() - apply function to each element
squared = list(map(lambda x: x**2, numbers))
print(squared)  # [1, 4, 9, 16, 25]

# filter() - keep elements that pass test
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(evens)  # [2, 4]

# reduce() - accumulate values
total = reduce(lambda acc, x: acc + x, numbers, 0)
print(total)  # 15

# More complex examples
words = ["hello", "world", "python", "programming"]

# Get lengths
lengths = list(map(len, words))
print(lengths)  # [5, 5, 6, 11]

# Filter long words
long_words = list(filter(lambda w: len(w) > 5, words))
print(long_words)  # ['python', 'programming']

# Find longest word
longest = reduce(lambda a, b: a if len(a) > len(b) else b, words)
print(longest)  # programming
```

### itertools Module

```python
import itertools

# count() - infinite counter
counter = itertools.count(start=10, step=2)
first_five = [next(counter) for _ in range(5)]
print(first_five)  # [10, 12, 14, 16, 18]

# cycle() - repeat sequence infinitely
colors = itertools.cycle(['red', 'green', 'blue'])
first_colors = [next(colors) for _ in range(7)]
print(first_colors)  # ['red', 'green', 'blue', 'red', 'green', 'blue', 'red']

# chain() - flatten nested iterables
list1 = [1, 2, 3]
list2 = [4, 5, 6]
chained = list(itertools.chain(list1, list2))
print(chained)  # [1, 2, 3, 4, 5, 6]

# combinations() - get all combinations
letters = ['A', 'B', 'C', 'D']
combos = list(itertools.combinations(letters, 2))
print(combos)  # [('A', 'B'), ('A', 'C'), ('A', 'D'), ('B', 'C'), ('B', 'D'), ('C', 'D')]

# groupby() - group consecutive elements
data = [1, 1, 2, 2, 2, 3, 1, 1]
grouped = [(key, list(group)) for key, group in itertools.groupby(data)]
print(grouped)  # [(1, [1, 1]), (2, [2, 2, 2]), (3, [3]), (1, [1, 1])]
```

### functools Module

```python
from functools import partial, lru_cache, singledispatch

# partial() - partial function application
def multiply(x, y, z):
    return x * y * z

# Create specialized functions
double = partial(multiply, 2, 1)  # x=2, y=1, z will be provided
print(double(5))  # 10

triple_and_square = partial(multiply, 3)  # x=3, y and z will be provided
print(triple_and_square(4, 2))  # 24

# lru_cache() - memoization for performance
@lru_cache(maxsize=128)
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(50))  # Fast due to caching
print(fibonacci.cache_info())  # Cache statistics

# singledispatch() - function overloading based on type
@singledispatch
def process_data(data):
    return f"Processing unknown type: {type(data)}"

@process_data.register
def _(data: int):
    return f"Processing integer: {data * 2}"

@process_data.register
def _(data: str):
    return f"Processing string: {data.upper()}""

@process_data.register
def _(data: list):
    return f"Processing list: {[x*2 for x in data]}"

print(process_data(42))        # Processing integer: 84
print(process_data("hello"))   # Processing string: HELLO
print(process_data([1, 2, 3])) # Processing list: [2, 4, 6]
```

## Advanced Functional Techniques

### Function Composition

```python
from functools import reduce

def compose(*functions):
    """Compose multiple functions into one"""
    return reduce(lambda f, g: lambda x: f(g(x)), functions, lambda x: x)

# Example functions
def add_one(x):
    return x + 1

def multiply_by_two(x):
    return x * 2

def square(x):
    return x ** 2

# Compose functions
transform = compose(square, multiply_by_two, add_one)
result = transform(3)  # ((3 + 1) * 2) ** 2 = 64
print(result)

# Pipeline approach
def pipe(value, *functions):
    """Apply functions in sequence to a value"""
    return reduce(lambda acc, func: func(acc), functions, value)

result2 = pipe(3, add_one, multiply_by_two, square)
print(result2)  # Same result: 64
```

### Currying

```python
def curry(func):
    """Convert a function to its curried version"""
    def curried(*args, **kwargs):
        if len(args) + len(kwargs) >= func.__code__.co_argcount:
            return func(*args, **kwargs)
        return lambda *more_args, **more_kwargs: curried(*(args + more_args), **{**kwargs, **more_kwargs})
    return curried

@curry
def add_three_numbers(a, b, c):
    return a + b + c

# Usage
add_5 = add_three_numbers(5)
add_5_and_3 = add_5(3)
result = add_5_and_3(2)  # 10

# Or in one call
result2 = add_three_numbers(1)(2)(3)  # 6
print(result, result2)
```

### Memoization Decorator

```python
def memoize(func):
    """Custom memoization decorator"""
    cache = {}
    
    @wraps(func)
    def wrapper(*args, **kwargs):
        # Create cache key from arguments
        key = str(args) + str(sorted(kwargs.items()))
        
        if key not in cache:
            cache[key] = func(*args, **kwargs)
            print(f"Computed {func.__name__}{args} = {cache[key]}")
        else:
            print(f"Retrieved {func.__name__}{args} from cache")
        
        return cache[key]
    
    wrapper.cache = cache  # Allow cache inspection
    return wrapper

@memoize
def expensive_calculation(n):
    """Simulate expensive calculation"""
    import time
    time.sleep(1)  # Simulate delay
    return n ** 2 + n

# Usage
print(expensive_calculation(5))  # Computed expensive_calculation(5,) = 30
print(expensive_calculation(5))  # Retrieved expensive_calculation(5,) from cache
```

## 💻 Hands-On Examples

### Example 1: Data Processing Pipeline

```python
from functools import reduce
from typing import List, Callable, Any

class DataPipeline:
    def __init__(self, data):
        self.data = data
    
    def map(self, func: Callable) -> 'DataPipeline':
        """Apply function to each element"""
        return DataPipeline([func(item) for item in self.data])
    
    def filter(self, predicate: Callable) -> 'DataPipeline':
        """Keep elements that satisfy predicate"""
        return DataPipeline([item for item in self.data if predicate(item)])
    
    def reduce(self, func: Callable, initial=None) -> Any:
        """Reduce pipeline to single value"""
        if initial is None:
            return reduce(func, self.data)
        return reduce(func, self.data, initial)
    
    def collect(self) -> List:
        """Get final results"""
        return self.data
    
    def __repr__(self):
        return f"DataPipeline({self.data})"

# Usage
sales_data = [
    {'name': 'Alice', 'sales': 1200, 'region': 'North'},
    {'name': 'Bob', 'sales': 800, 'region': 'South'},
    {'name': 'Charlie', 'sales': 1500, 'region': 'North'},
    {'name': 'Diana', 'sales': 950, 'region': 'East'},
]

# Process data functionally
result = (DataPipeline(sales_data)
          .filter(lambda x: x['sales'] > 1000)
          .map(lambda x: {**x, 'bonus': x['sales'] * 0.1})
          .collect())

print(result)
```

### Example 2: Validation System

```python
from functools import partial
from typing import Any, Callable, List, Union

def validate_type(expected_type: type, value: Any) -> bool:
    """Validate value type"""
    return isinstance(value, expected_type)

def validate_range(min_val: float, max_val: float, value: float) -> bool:
    """Validate value is in range"""
    return min_val <= value <= max_val

def validate_length(min_len: int, max_len: int, value: str) -> bool:
    """Validate string length"""
    return min_len <= len(value) <= max_len

def validate_pattern(pattern: str, value: str) -> bool:
    """Validate string matches pattern"""
    import re
    return bool(re.match(pattern, value))

class Validator:
    def __init__(self, name: str):
        self.name = name
        self.validators: List[Callable] = []
    
    def add_validator(self, validator: Callable) -> 'Validator':
        self.validators.append(validator)
        return self
    
    def validate(self, value: Any) -> tuple[bool, List[str]]:
        errors = []
        for validator in self.validators:
            if not validator(value):
                errors.append(f"Validation failed for {self.name}")
        return len(errors) == 0, errors

# Create specialized validators using partial
age_validator = (Validator("age")
                .add_validator(partial(validate_type, int))
                .add_validator(partial(validate_range, 0, 120)))

name_validator = (Validator("name")
                 .add_validator(partial(validate_type, str))
                 .add_validator(partial(validate_length, 2, 50)))

email_validator = (Validator("email")
                  .add_validator(partial(validate_type, str))
                  .add_validator(partial(validate_pattern, r'^[\w\.-]+@[\w\.-]+\.\w+$')))

# Test validation
print(age_validator.validate(25))     # (True, [])
print(age_validator.validate(150))    # (False, ['Validation failed for age'])
print(email_validator.validate("test@example.com"))  # (True, [])
```

### Example 3: Event System with Decorators

```python
from functools import wraps
from typing import Dict, List, Callable

class EventSystem:
    def __init__(self):
        self.listeners: Dict[str, List[Callable]] = {}
        self.middleware: List[Callable] = []
    
    def on(self, event: str):
        """Decorator to register event listeners"""
        def decorator(func):
            if event not in self.listeners:
                self.listeners[event] = []
            self.listeners[event].append(func)
            return func
        return decorator
    
    def middleware_decorator(self, func):
        """Decorator to register middleware"""
        self.middleware.append(func)
        return func
    
    def emit(self, event: str, *args, **kwargs):
        """Emit event to all listeners"""
        # Apply middleware
        for middleware in self.middleware:
            args, kwargs = middleware(event, args, kwargs)
        
        # Call listeners
        if event in self.listeners:
            for listener in self.listeners[event]:
                listener(*args, **kwargs)

# Usage
events = EventSystem()

@events.middleware_decorator
def logging_middleware(event, args, kwargs):
    print(f"Event '{event}' triggered with args: {args}, kwargs: {kwargs}")
    return args, kwargs

@events.on('user_registered')
def send_welcome_email(user_id, email):
    print(f"Sending welcome email to {email}")

@events.on('user_registered')
def create_user_profile(user_id, email):
    print(f"Creating profile for user {user_id}")

@events.on('user_registered')
def track_analytics(user_id, email):
    print(f"Tracking user registration: {user_id}")

# Emit event
events.emit('user_registered', user_id=123, email='newuser@example.com')
```

## 🏋️ Practice Exercises

### Exercise 1: Function Composition
Create a decorator that allows function composition using the `>>` operator.

```python
@composable
def add_one(x):
    return x + 1

@composable  
def multiply_by_two(x):
    return x * 2

@composable
def square(x):
    return x ** 2

# Should work like: result = (add_one >> multiply_by_two >> square)(5)
```

### Exercise 2: Retry with Backoff
Implement a retry decorator with exponential backoff.

### Exercise 3: Functional List Operations
Create a functional list class with chainable operations (map, filter, reduce, etc.).

### Exercise 4: Cache with TTL
Implement a caching decorator with time-to-live (TTL) functionality.

## 🎯 Mini Projects

### Project 1: Functional Calculator
Build a calculator using only functional programming concepts:
- No mutable state
- Functions as first-class citizens
- Composition and higher-order functions

### Project 2: Data Transformation Engine
Create a data transformation system:
- Configurable transformation pipelines
- Function composition
- Error handling with functional approaches
- Plugin system using decorators

### Project 3: Async Rate Limiter
Build a rate limiting system using decorators:
- Token bucket algorithm
- Configurable rates
- Async/await support
- Decorator-based API

## 🔍 Common Pitfalls

1. **Overusing Lambdas**: Use regular functions for complex logic
2. **Decorator Stacking Issues**: Be careful with decorator order
3. **Closure Memory Leaks**: Be aware of captured variables
4. **Performance with Deep Recursion**: Consider iterative alternatives

## 📚 Additional Resources

- "Functional Python Programming" by Steven Lott
- "Fluent Python" by Luciano Ramalho
- Python's functools documentation
- itertools documentation

---

_This module introduces powerful functional programming concepts that will make your code more modular, testable, and maintainable._
