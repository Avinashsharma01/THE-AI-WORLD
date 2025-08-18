# Module 4: Functions & Scope

## 🎯 Learning Objectives

By the end of this module, you will:

-   Create and use functions to organize code effectively
-   Master function parameters and return values
-   Work with default parameters, keyword arguments, and *args/**kwargs
-   Understand variable scope (local, global, nonlocal)
-   Use lambda functions for simple operations
-   Implement recursive functions
-   Apply best practices for function design and documentation
-   Handle function errors and edge cases

## 📖 Theory

### What are Functions?

Functions are reusable blocks of code that perform specific tasks. They are fundamental building blocks that help organize code, reduce repetition, and make programs easier to understand and maintain.

**Think of functions as:**
- Mini-programs within your program
- Black boxes that take input and produce output
- Tools that you can use multiple times
- Ways to break complex problems into smaller pieces

### Benefits of Using Functions

1. **Code Reusability**: Write once, use many times
2. **Organization**: Break complex code into manageable chunks
3. **Maintainability**: Easier to fix bugs and make changes
4. **Testing**: Test individual parts of your program
5. **Collaboration**: Team members can work on different functions

## 🔧 Function Basics

### 1. Function Definition and Calling

#### Basic Syntax

```python
def function_name(parameters):
    """Optional docstring describing the function"""
    # Function body - the code that runs
    return value  # Optional - sends data back
```

#### Simple Example

```python
# Define a function
def greet():
    """A simple greeting function"""
    print("Hello, World!")

# Call the function
greet()  # Output: Hello, World!
```

#### Function with Logic

```python
def check_even_odd(number):
    """Check if a number is even or odd"""
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"

# Using the function
result = check_even_odd(7)
print(f"7 is {result}")  # Output: 7 is Odd
```

### 2. Parameters and Arguments

Parameters are variables in the function definition, while arguments are the actual values passed to the function.

#### Single Parameter

```python
def square(number):
    """Calculate the square of a number"""
    return number ** 2

# Function call with argument
result = square(5)
print(result)  # Output: 25
```

#### Multiple Parameters

```python
def add_numbers(a, b, c):
    """Add three numbers together"""
    return a + b + c

# Positional arguments
sum_result = add_numbers(10, 20, 30)
print(sum_result)  # Output: 60
```

#### Parameter Order Matters

```python
def introduce(name, age, city):
    """Introduce a person"""
    return f"Hi, I'm {name}, {age} years old from {city}"

# Order matters with positional arguments
print(introduce("Alice", 25, "New York"))
# Output: Hi, I'm Alice, 25 years old from New York
```

### 3. Return Values

Functions can return data using the `return` statement.

#### Single Return Value

```python
def calculate_area(length, width):
    """Calculate rectangle area"""
    area = length * width
    return area

# Store returned value
room_area = calculate_area(12, 10)
print(f"Room area: {room_area} sq ft")  # Output: Room area: 120 sq ft
```

#### Multiple Return Values

```python
def get_name_parts(full_name):
    """Split full name into first and last name"""
    parts = full_name.split()
    first_name = parts[0]
    last_name = parts[-1] if len(parts) > 1 else ""
    return first_name, last_name

# Unpack multiple return values
first, last = get_name_parts("John Smith")
print(f"First: {first}, Last: {last}")  # Output: First: John, Last: Smith
```

#### Functions Without Return (None)

```python
def print_report(name, score):
    """Print a student report"""
    print(f"Student: {name}")
    print(f"Score: {score}")
    # No return statement - returns None by default

result = print_report("Alice", 95)
print(result)  # Output: None
```

### 4. Default Parameters

Default parameters provide default values when arguments are not provided.

#### Basic Default Parameters

```python
def greet_user(name, greeting="Hello"):
    """Greet a user with optional custom greeting"""
    return f"{greeting}, {name}!"

# Using default parameter
print(greet_user("Alice"))  # Output: Hello, Alice!

# Overriding default parameter
print(greet_user("Bob", "Hi"))  # Output: Hi, Bob!
```

#### Multiple Default Parameters

```python
def create_profile(name, age=0, city="Unknown", country="USA"):
    """Create a user profile with defaults"""
    profile = {
        "name": name,
        "age": age,
        "city": city,
        "country": country
    }
    return profile

# Using various combinations
print(create_profile("John"))
print(create_profile("Jane", 25))
print(create_profile("Bob", 30, "Seattle"))
```

#### ⚠️ Mutable Default Parameters (Common Pitfall)

```python
# WRONG - Dangerous!
def add_item_wrong(item, my_list=[]):
    my_list.append(item)
    return my_list

# RIGHT - Safe approach
def add_item_correct(item, my_list=None):
    if my_list is None:
        my_list = []
    my_list.append(item)
    return my_list

# Demonstrate the problem
list1 = add_item_wrong("apple")
list2 = add_item_wrong("banana")  # This will have both items!
print(list2)  # Output: ['apple', 'banana'] - Not what we expected!
```

### 5. Keyword Arguments

Keyword arguments allow you to pass arguments by parameter name, making code more readable and flexible.

#### Basic Keyword Arguments

```python
def describe_pet(name, animal_type, age=0):
    """Describe a pet"""
    print(f"Pet name: {name}")
    print(f"Animal type: {animal_type}")
    print(f"Age: {age}")

# Positional arguments
describe_pet("Buddy", "dog", 3)

# Keyword arguments
describe_pet(name="Whiskers", animal_type="cat", age=2)
describe_pet(animal_type="bird", name="Tweety")  # Order doesn't matter

# Mixed (positional first, then keyword)
describe_pet("Rex", animal_type="dog", age=5)
```

### 6. Variable-Length Arguments (*args and **kwargs)

#### *args - Variable Positional Arguments

```python
def sum_all(*args):
    """Sum any number of arguments"""
    total = 0
    for number in args:
        total += number
    return total

print(sum_all(1, 2, 3))        # Output: 6
print(sum_all(1, 2, 3, 4, 5))  # Output: 15
print(sum_all())               # Output: 0
```

#### **kwargs - Variable Keyword Arguments

```python
def create_student(**kwargs):
    """Create a student record with flexible attributes"""
    student = {}
    for key, value in kwargs.items():
        student[key] = value
    return student

# Flexible function calls
student1 = create_student(name="Alice", age=20, major="Computer Science")
student2 = create_student(name="Bob", grade=95, semester="Fall")
print(student1)
print(student2)
```

#### Combining All Parameter Types

```python
def complex_function(required, default_param="default", *args, **kwargs):
    """Demonstrate all parameter types"""
    print(f"Required: {required}")
    print(f"Default: {default_param}")
    print(f"Args: {args}")
    print(f"Kwargs: {kwargs}")

complex_function("must_have", "custom", 1, 2, 3, name="Alice", age=25)
```

## 🔍 Variable Scope

Scope determines where variables can be accessed in your code.

### Local Scope

```python
def my_function():
    local_var = "I'm local!"  # Only exists inside the function
    print(local_var)

my_function()  # Output: I'm local!
# print(local_var)  # Error! local_var doesn't exist here
```

### Global Scope

```python
global_var = "I'm global!"  # Available everywhere

def access_global():
    print(global_var)  # Can read global variable

access_global()  # Output: I'm global!
print(global_var)  # Output: I'm global!
```

### Global Keyword

```python
counter = 0  # Global variable

def increment_counter():
    global counter  # Declare we're modifying the global
    counter += 1

def get_counter():
    return counter  # Just reading, no global needed

increment_counter()
increment_counter()
print(get_counter())  # Output: 2
```

### Nonlocal Keyword (Nested Functions)

```python
def outer_function():
    x = 10  # Enclosing scope
    
    def inner_function():
        nonlocal x  # Refer to the enclosing x
        x += 5
        print(f"Inner x: {x}")
    
    inner_function()
    print(f"Outer x: {x}")

outer_function()
# Output: Inner x: 15
#         Outer x: 15
```

### Scope Resolution (LEGB Rule)

Python looks for variables in this order:
1. **L**ocal - Inside the current function
2. **E**nclosing - Inside enclosing functions
3. **G**lobal - At the module level
4. **B**uilt-in - Built-in names like print, len

```python
built_in_name = len  # Built-in function
global_name = "global"

def outer():
    enclosing_name = "enclosing"
    
    def inner():
        local_name = "local"
        print(f"Local: {local_name}")
        print(f"Enclosing: {enclosing_name}")
        print(f"Global: {global_name}")
        print(f"Built-in: {built_in_name([1,2,3])}")
    
    inner()

outer()
```

## ⚡ Lambda Functions

Lambda functions are small, anonymous functions defined inline.

### Basic Lambda Syntax

```python
# Regular function
def square(x):
    return x ** 2

# Lambda equivalent
square_lambda = lambda x: x ** 2

print(square(5))        # Output: 25
print(square_lambda(5)) # Output: 25
```

### Lambda with Multiple Parameters

```python
# Lambda with two parameters
add = lambda x, y: x + y
print(add(5, 3))  # Output: 8

# Lambda with conditional logic
max_value = lambda a, b: a if a > b else b
print(max_value(10, 20))  # Output: 20
```

### Lambda in Higher-Order Functions

```python
# With map()
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
print(squared)  # Output: [1, 4, 9, 16, 25]

# With filter()
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)  # Output: [2, 4]

# With sorted()
students = [("Alice", 85), ("Bob", 92), ("Charlie", 78)]
sorted_by_grade = sorted(students, key=lambda student: student[1])
print(sorted_by_grade)  # Output: [('Charlie', 78), ('Alice', 85), ('Bob', 92)]
```

## 🔄 Recursive Functions

Recursion is when a function calls itself to solve smaller versions of the same problem.

### Basic Recursion Example

```python
def factorial(n):
    """Calculate factorial using recursion"""
    # Base case - stop condition
    if n == 0 or n == 1:
        return 1
    # Recursive case - function calls itself
    else:
        return n * factorial(n - 1)

print(factorial(5))  # Output: 120 (5 * 4 * 3 * 2 * 1)
```

### Fibonacci Sequence

```python
def fibonacci(n):
    """Generate nth Fibonacci number"""
    if n <= 1:
        return n
    else:
        return fibonacci(n-1) + fibonacci(n-2)

# Generate first 10 Fibonacci numbers
for i in range(10):
    print(f"F({i}) = {fibonacci(i)}")
```

### Directory Tree Traversal

```python
import os

def list_files(directory, indent=0):
    """Recursively list all files in a directory"""
    try:
        items = os.listdir(directory)
        for item in items:
            path = os.path.join(directory, item)
            print("  " * indent + item)
            if os.path.isdir(path):
                list_files(path, indent + 1)
    except PermissionError:
        print("  " * indent + "[Permission Denied]")

# list_files("C:/Users")  # Uncomment to test
```

## 📚 Function Documentation

Good documentation makes your functions easier to understand and use.

### Docstrings

```python
def calculate_bmi(weight, height):
    """
    Calculate Body Mass Index (BMI).
    
    Args:
        weight (float): Weight in kilograms
        height (float): Height in meters
    
    Returns:
        float: BMI value
    
    Raises:
        ValueError: If weight or height is not positive
    
    Example:
        >>> calculate_bmi(70, 1.75)
        22.86
    """
    if weight <= 0 or height <= 0:
        raise ValueError("Weight and height must be positive")
    
    bmi = weight / (height ** 2)
    return round(bmi, 2)

# Access docstring
print(calculate_bmi.__doc__)
help(calculate_bmi)
```

### Type Hints (Python 3.5+)

```python
from typing import List, Tuple, Optional

def process_grades(grades: List[float]) -> Tuple[float, float, float]:
    """
    Process a list of grades and return statistics.
    
    Args:
        grades: List of grade values
    
    Returns:
        Tuple containing (average, minimum, maximum)
    """
    if not grades:
        return 0.0, 0.0, 0.0
    
    average = sum(grades) / len(grades)
    minimum = min(grades)
    maximum = max(grades)
    
    return average, minimum, maximum

def find_student(students: List[dict], name: str) -> Optional[dict]:
    """Find a student by name."""
    for student in students:
        if student.get('name') == name:
            return student
    return None
```

## ✅ Best Practices

### 1. Function Naming

```python
# Good - descriptive names
def calculate_tax(income, tax_rate):
    return income * tax_rate

def is_valid_email(email):
    return "@" in email and "." in email

# Bad - unclear names
def calc(x, y):
    return x * y

def check(e):
    return "@" in e and "." in e
```

### 2. Function Size

```python
# Good - single responsibility
def get_user_input():
    """Get and validate user input"""
    return input("Enter a number: ")

def validate_number(user_input):
    """Validate that input is a number"""
    try:
        return float(user_input)
    except ValueError:
        return None

def calculate_result(number):
    """Perform calculation on number"""
    return number ** 2

# Bad - doing too much
def do_everything():
    """This function does too many things"""
    user_input = input("Enter a number: ")
    try:
        number = float(user_input)
        result = number ** 2
        print(f"Result: {result}")
        with open("results.txt", "w") as file:
            file.write(str(result))
        return result
    except ValueError:
        print("Invalid input")
        return None
```

### 3. Error Handling

```python
def safe_divide(a, b):
    """Safely divide two numbers"""
    try:
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    except TypeError:
        raise TypeError("Arguments must be numbers")

def read_file_safe(filename):
    """Safely read a file with proper error handling"""
    try:
        with open(filename, 'r') as file:
            return file.read()
    except FileNotFoundError:
        print(f"File {filename} not found")
        return None
    except PermissionError:
        print(f"Permission denied to read {filename}")
        return None
```

## 💻 Practical Examples

### Example 1: Text Processing Functions

```python
def clean_text(text):
    """Clean and normalize text"""
    # Remove extra whitespace and convert to lowercase
    return text.strip().lower()

def count_words(text):
    """Count words in text"""
    words = text.split()
    return len(words)

def extract_emails(text):
    """Extract email addresses from text"""
    import re
    pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    return re.findall(pattern, text)

# Usage
sample_text = "  Contact us at support@company.com or sales@company.com  "
cleaned = clean_text(sample_text)
word_count = count_words(cleaned)
emails = extract_emails(sample_text)

print(f"Cleaned: '{cleaned}'")
print(f"Word count: {word_count}")
print(f"Emails: {emails}")
```

### Example 2: Mathematical Functions

```python
def is_prime(n):
    """Check if a number is prime"""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def generate_primes(limit):
    """Generate prime numbers up to a limit"""
    primes = []
    for num in range(2, limit + 1):
        if is_prime(num):
            primes.append(num)
    return primes

def gcd(a, b):
    """Calculate Greatest Common Divisor using Euclidean algorithm"""
    while b:
        a, b = b, a % b
    return a

def lcm(a, b):
    """Calculate Least Common Multiple"""
    return abs(a * b) // gcd(a, b)

# Usage
print(f"Is 17 prime? {is_prime(17)}")
print(f"Primes up to 20: {generate_primes(20)}")
print(f"GCD of 48 and 18: {gcd(48, 18)}")
print(f"LCM of 12 and 8: {lcm(12, 8)}")
```

### Example 3: Data Processing Functions

```python
def calculate_statistics(data):
    """Calculate basic statistics for a dataset"""
    if not data:
        return None
    
    total = sum(data)
    count = len(data)
    mean = total / count
    
    sorted_data = sorted(data)
    n = len(sorted_data)
    median = (sorted_data[n//2] + sorted_data[~(n//2)]) / 2
    
    variance = sum((x - mean) ** 2 for x in data) / count
    std_dev = variance ** 0.5
    
    return {
        'count': count,
        'sum': total,
        'mean': mean,
        'median': median,
        'std_dev': std_dev,
        'min': min(data),
        'max': max(data)
    }

def filter_data(data, condition):
    """Filter data based on a condition function"""
    return [item for item in data if condition(item)]

def group_by_key(data, key_func):
    """Group data by a key function"""
    groups = {}
    for item in data:
        key = key_func(item)
        if key not in groups:
            groups[key] = []
        groups[key].append(item)
    return groups

# Usage
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
stats = calculate_statistics(numbers)
even_numbers = filter_data(numbers, lambda x: x % 2 == 0)

students = [
    {'name': 'Alice', 'grade': 85, 'class': 'A'},
    {'name': 'Bob', 'grade': 92, 'class': 'B'},
    {'name': 'Charlie', 'grade': 78, 'class': 'A'}
]
grouped = group_by_key(students, lambda s: s['class'])

print(f"Statistics: {stats}")
print(f"Even numbers: {even_numbers}")
print(f"Grouped by class: {grouped}")
```

## 🚀 Mini-Project: Personal Finance Calculator

Create a comprehensive calculator with multiple functions:

```python
def calculate_compound_interest(principal, rate, time, compounds_per_year=1):
    """Calculate compound interest"""
    amount = principal * (1 + rate / compounds_per_year) ** (compounds_per_year * time)
    interest = amount - principal
    return round(amount, 2), round(interest, 2)

def calculate_loan_payment(principal, rate, years):
    """Calculate monthly loan payment"""
    months = years * 12
    monthly_rate = rate / 12
    if rate == 0:
        return principal / months
    
    payment = principal * (monthly_rate * (1 + monthly_rate) ** months) / \
               ((1 + monthly_rate) ** months - 1)
    return round(payment, 2)

def budget_analyzer(income, expenses):
    """Analyze budget and provide recommendations"""
    total_expenses = sum(expenses.values())
    remaining = income - total_expenses
    
    analysis = {
        'total_income': income,
        'total_expenses': total_expenses,
        'remaining': remaining,
        'savings_rate': (remaining / income) * 100 if income > 0 else 0
    }
    
    # Recommendations
    recommendations = []
    if analysis['savings_rate'] < 20:
        recommendations.append("Consider increasing your savings rate to at least 20%")
    
    largest_expense = max(expenses.items(), key=lambda x: x[1])
    recommendations.append(f"Your largest expense is {largest_expense[0]}: ${largest_expense[1]}")
    
    analysis['recommendations'] = recommendations
    return analysis

def retirement_calculator(current_age, retirement_age, current_savings, monthly_contribution, annual_return):
    """Calculate retirement savings projection"""
    years = retirement_age - current_age
    monthly_return = annual_return / 12
    months = years * 12
    
    # Future value of current savings
    future_current = current_savings * (1 + annual_return) ** years
    
    # Future value of monthly contributions
    if monthly_return > 0:
        future_contributions = monthly_contribution * \
                             (((1 + monthly_return) ** months - 1) / monthly_return)
    else:
        future_contributions = monthly_contribution * months
    
    total_retirement = future_current + future_contributions
    
    return {
        'current_age': current_age,
        'retirement_age': retirement_age,
        'years_to_retirement': years,
        'total_at_retirement': round(total_retirement, 2),
        'total_contributions': monthly_contribution * months,
        'growth_from_interest': round(total_retirement - current_savings - (monthly_contribution * months), 2)
    }

# Example usage
if __name__ == "__main__":
    # Test compound interest
    amount, interest = calculate_compound_interest(1000, 0.05, 5, 12)
    print(f"After 5 years: ${amount}, Interest earned: ${interest}")
    
    # Test loan payment
    payment = calculate_loan_payment(200000, 0.045, 30)
    print(f"Monthly payment: ${payment}")
    
    # Test budget analyzer
    monthly_budget = budget_analyzer(5000, {
        'rent': 1500,
        'food': 800,
        'transportation': 400,
        'utilities': 200,
        'entertainment': 300
    })
    print(f"Budget analysis: {monthly_budget}")
    
    # Test retirement calculator
    retirement = retirement_calculator(25, 65, 5000, 500, 0.07)
    print(f"Retirement projection: {retirement}")
```

## 🎯 Practice Exercises

### Exercise 1: Temperature Converter

Create functions to convert between temperature scales:

```python
def celsius_to_fahrenheit(celsius):
    # Your code here
    pass

def fahrenheit_to_celsius(fahrenheit):
    # Your code here
    pass

def celsius_to_kelvin(celsius):
    # Your code here
    pass

def kelvin_to_celsius(kelvin):
    # Your code here
    pass

# Test your functions
print(celsius_to_fahrenheit(0))    # Should output 32.0
print(fahrenheit_to_celsius(212))  # Should output 100.0
```

### Exercise 2: Password Validator

Create a function that validates passwords based on criteria:

```python
def validate_password(password):
    """
    Validate password based on:
    - At least 8 characters long
    - Contains uppercase and lowercase letters
    - Contains at least one digit
    - Contains at least one special character
    
    Returns: (is_valid: bool, messages: list)
    """
    # Your code here
    pass

# Test cases
test_passwords = ["password", "Password1", "Password1!", "Pw1!"]
for pwd in test_passwords:
    valid, messages = validate_password(pwd)
    print(f"'{pwd}': Valid={valid}, Messages={messages}")
```

### Exercise 3: List Utilities

Create utility functions for working with lists:

```python
def find_duplicates(lst):
    """Find duplicate items in a list"""
    # Your code here
    pass

def remove_duplicates(lst):
    """Remove duplicates while preserving order"""
    # Your code here
    pass

def merge_sorted_lists(list1, list2):
    """Merge two sorted lists into one sorted list"""
    # Your code here
    pass

def chunk_list(lst, chunk_size):
    """Split a list into chunks of specified size"""
    # Your code here
    pass

# Test your functions
numbers = [1, 2, 3, 2, 4, 3, 5]
print(f"Duplicates: {find_duplicates(numbers)}")
print(f"No duplicates: {remove_duplicates(numbers)}")
print(f"Merged: {merge_sorted_lists([1, 3, 5], [2, 4, 6])}")
print(f"Chunked: {chunk_list([1, 2, 3, 4, 5, 6, 7], 3)}")
```

## 🏆 Challenge Projects

### Project 1: Grade Management System

Create a complete grade management system with functions for:
- Adding students and grades
- Calculating averages
- Generating reports
- Finding top performers

### Project 2: Text Analysis Tool

Build a text analysis tool with functions for:
- Reading text from files
- Counting words, sentences, paragraphs
- Finding most common words
- Calculating readability metrics

### Project 3: Simple Banking System

Create a banking system with functions for:
- Account creation and management
- Deposits and withdrawals
- Interest calculations
- Transaction history

## 📋 Summary

Functions are essential building blocks in Python programming. Key takeaways:

1. **Functions organize code** into reusable, manageable pieces
2. **Parameters and arguments** make functions flexible
3. **Return values** let functions provide results
4. **Scope rules** determine variable accessibility
5. **Default parameters** provide flexibility
6. **Lambda functions** offer concise syntax for simple operations
7. **Recursion** solves problems by breaking them into smaller pieces
8. **Documentation** makes functions easier to understand and use
9. **Best practices** lead to maintainable, readable code

## 🔗 Next Steps

After mastering functions, you'll be ready for:
- **Module 5: Data Structures** - Working with lists, tuples, sets, and dictionaries
- More complex function concepts like generators and decorators
- Object-oriented programming where functions become methods

Remember: Functions are tools that help you write better, more organized code. Practice creating your own functions for common tasks you encounter!

---

_Keep practicing and experimenting with functions. The more you use them, the more natural they'll become!_
