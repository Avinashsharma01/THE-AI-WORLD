# Module 2: Variables, Data Types & Operators

## 🎯 Learning Objectives

By the end of this module, you will:

-   Understand what variables are and how to use them
-   Learn about Python's built-in data types
-   Master arithmetic, comparison, and logical operators
-   Understand type conversion and type checking
-   Work with string operations and formatting
-   Apply operator precedence rules

## 📖 Theory

### What are Variables?

Variables are containers that store data values. Think of them as labeled boxes where you can put information and retrieve it later.

```python
# Creating variables
name = "Alice"          # String variable
age = 25               # Integer variable
height = 5.6           # Float variable
is_student = True      # Boolean variable
```

### Variable Naming Rules

1. **Must start** with a letter (a-z, A-Z) or underscore (\_)
2. **Can contain** letters, numbers, and underscores
3. **Case-sensitive** (age and Age are different)
4. **Cannot use** Python keywords (if, for, while, etc.)

```python
# Valid variable names
first_name = "John"
age_2023 = 30
_private_var = "secret"
userName = "alice123"

# Invalid variable names
# 2age = 30        # Can't start with number
# first-name = ""  # Can't use hyphen
# class = "Math"   # Can't use keywords
```

### Python Data Types

#### 1. Numeric Types

```python
# Integer (int) - whole numbers
age = 25
count = -10
big_number = 1000000

# Float - decimal numbers
price = 19.99
temperature = -3.5
pi = 3.14159

# Complex - for advanced math
complex_num = 3 + 4j
```

#### 2. Text Type

```python
# String (str) - text data
name = "Python"
message = 'Hello, World!'
multiline = """This is a
multiline string"""

# String indexing (starts at 0)
word = "Python"
print(word[0])    # P
print(word[-1])   # n (last character)
```

#### 3. Boolean Type

```python
# Boolean (bool) - True or False
is_raining = True
is_sunny = False
has_license = True

# Boolean from expressions
is_adult = age >= 18
is_even = number % 2 == 0
```

#### 4. Sequence Types (Preview)

```python
# List - ordered, changeable collection
colors = ["red", "green", "blue"]

# Tuple - ordered, unchangeable collection
coordinates = (10, 20)

# Range - sequence of numbers
numbers = range(1, 6)  # 1, 2, 3, 4, 5
```

### Operators

#### Arithmetic Operators

```python
a = 10
b = 3

print(a + b)    # Addition: 13
print(a - b)    # Subtraction: 7
print(a * b)    # Multiplication: 30
print(a / b)    # Division: 3.333...
print(a // b)   # Floor division: 3
print(a % b)    # Modulus (remainder): 1
print(a ** b)   # Exponentiation: 1000
```

#### Comparison Operators

```python
x = 5
y = 3

print(x == y)   # Equal to: False
print(x != y)   # Not equal to: True
print(x > y)    # Greater than: True
print(x < y)    # Less than: False
print(x >= y)   # Greater than or equal: True
print(x <= y)   # Less than or equal: False
```

#### Logical Operators

```python
a = True
b = False

print(a and b)  # AND: False
print(a or b)   # OR: True
print(not a)    # NOT: False

# Practical example
age = 20
has_id = True
can_vote = age >= 18 and has_id  # True
```

#### Assignment Operators

```python
x = 10          # Basic assignment
x += 5          # Same as: x = x + 5
x -= 3          # Same as: x = x - 3
x *= 2          # Same as: x = x * 2
x /= 4          # Same as: x = x / 4
```

### Type Checking and Conversion

#### Checking Types

```python
name = "Alice"
age = 25

print(type(name))       # <class 'str'>
print(type(age))        # <class 'int'>
print(isinstance(age, int))  # True
```

#### Type Conversion

```python
# String to number
age_str = "25"
age_int = int(age_str)      # Convert to integer
price_str = "19.99"
price_float = float(price_str)  # Convert to float

# Number to string
age = 25
age_str = str(age)          # "25"

# Boolean conversions
bool(1)         # True
bool(0)         # False
bool("hello")   # True
bool("")        # False
```

### String Operations

#### String Methods

```python
text = "  Hello, World!  "

print(text.upper())        # "  HELLO, WORLD!  "
print(text.lower())        # "  hello, world!  "
print(text.strip())        # "Hello, World!"
print(text.replace("Hello", "Hi"))  # "  Hi, World!  "
print(len(text))           # 17

# Checking string content
email = "user@example.com"
print(email.startswith("user"))     # True
print(email.endswith(".com"))       # True
print("@" in email)                 # True
```

#### String Formatting

```python
name = "Alice"
age = 25

# f-string (recommended, Python 3.6+)
message = f"My name is {name} and I am {age} years old"

# .format() method
message = "My name is {} and I am {} years old".format(name, age)

# % formatting (older style)
message = "My name is %s and I am %d years old" % (name, age)
```

### Operator Precedence

Python follows mathematical order of operations:

1. **Parentheses**: `()`
2. **Exponentiation**: `**`
3. **Multiplication, Division, Modulus**: `*`, `/`, `//`, `%`
4. **Addition, Subtraction**: `+`, `-`
5. **Comparison**: `==`, `!=`, `<`, `>`, `<=`, `>=`
6. **Logical NOT**: `not`
7. **Logical AND**: `and`
8. **Logical OR**: `or`

```python
result = 2 + 3 * 4      # 14 (not 20)
result = (2 + 3) * 4    # 20
result = 2 ** 3 * 4     # 32 (2^3 = 8, then 8*4)
```

## 🔧 Practice Exercises

### Exercise 1: Variable Playground

Create variables of different types and practice basic operations.

### Exercise 2: Data Type Detective

Write a program that takes different inputs and identifies their types.

### Exercise 3: String Manipulator

Practice string operations and formatting.

### Exercise 4: Calculator with Variables

Build a calculator that stores results in variables.

### Exercise 5: Boolean Logic Puzzles

Solve logic problems using boolean operators.

## 🎯 Mini Project: Personal Information System

Create a program that:

1. Stores personal information in variables
2. Performs calculations (age in days, BMI, etc.)
3. Formats output nicely
4. Demonstrates type conversion

## 📚 Key Concepts to Remember

-   Variables are case-sensitive and must follow naming rules
-   Python has dynamic typing (no need to declare types)
-   Use meaningful variable names for code readability
-   f-strings are the preferred way to format strings
-   Operator precedence follows mathematical rules
-   Type conversion is explicit in Python

## ✅ Module 2 Checklist

-   [ ] Can create and use variables correctly
-   [ ] Understand all basic data types
-   [ ] Can use arithmetic, comparison, and logical operators
-   [ ] Know how to check and convert types
-   [ ] Can manipulate and format strings
-   [ ] Understand operator precedence
-   [ ] Completed all exercises
-   [ ] Built the mini project

## 🚀 Next Steps

Proceed to **Module 3: Control Structures** where you'll learn to make decisions and repeat actions in your programs using if statements and loops.

---

_Practice Tip: Try to break things! Experiment with different combinations of operators and data types to see what works and what doesn't. Error messages are learning opportunities!_
