# Module 3: Control Structures (Conditionals & Loops)

## 🎯 Learning Objectives

By the end of this module, you will:

-   Make decisions in your code using if, elif, and else statements
-   Understand conditional logic and boolean expressions
-   Use for loops to repeat actions
-   Use while loops for conditional repetition
-   Control loop execution with break and continue
-   Apply nested loops and conditionals
-   Handle user input effectively

## 📖 Theory

### Conditional Statements

Programs need to make decisions based on different conditions. This is where conditional statements come in.

#### Basic if Statement

```python
age = 18

if age >= 18:
    print("You are an adult")
    print("You can vote!")
```

#### if-else Statement

```python
temperature = 25

if temperature > 30:
    print("It's hot outside!")
else:
    print("It's not too hot")
```

#### if-elif-else Statement

```python
grade = 85

if grade >= 90:
    print("Grade: A")
elif grade >= 80:
    print("Grade: B")
elif grade >= 70:
    print("Grade: C")
elif grade >= 60:
    print("Grade: D")
else:
    print("Grade: F")
```

#### Nested Conditionals

```python
weather = "sunny"
temperature = 25

if weather == "sunny":
    if temperature > 20:
        print("Perfect day for a picnic!")
    else:
        print("Sunny but cold")
else:
    print("Not sunny today")
```

### Boolean Logic in Conditionals

#### Multiple Conditions

```python
age = 20
has_license = True

# AND operator
if age >= 18 and has_license:
    print("You can drive!")

# OR operator
if age < 16 or not has_license:
    print("You cannot drive")

# Complex conditions
is_weekend = True
is_holiday = False

if (is_weekend or is_holiday) and weather == "sunny":
    print("Great day for outdoor activities!")
```

#### Truthy and Falsy Values

```python
# Falsy values: False, 0, "", [], {}, None
if 0:
    print("This won't print")

if "hello":
    print("Non-empty strings are truthy")

if [1, 2, 3]:
    print("Non-empty lists are truthy")

# Checking for empty values
name = input("Enter your name: ")
if name:
    print(f"Hello, {name}!")
else:
    print("You didn't enter a name")
```

### Loops

Loops allow you to repeat code multiple times, which is essential for automation and processing data.

#### for Loops

**Iterating over ranges:**

```python
# Print numbers 0 to 4
for i in range(5):
    print(i)

# Print numbers 1 to 5
for i in range(1, 6):
    print(i)

# Print even numbers from 0 to 10
for i in range(0, 11, 2):
    print(i)
```

**Iterating over strings:**

```python
word = "Python"
for letter in word:
    print(letter)

# With index
for i, letter in enumerate(word):
    print(f"Index {i}: {letter}")
```

**Iterating over lists:**

```python
colors = ["red", "green", "blue"]
for color in colors:
    print(f"I like {color}")

# With index
for i, color in enumerate(colors):
    print(f"{i + 1}. {color}")
```

#### while Loops

```python
# Basic while loop
count = 0
while count < 5:
    print(f"Count: {count}")
    count += 1

# User input loop
password = ""
while password != "secret":
    password = input("Enter password: ")
    if password != "secret":
        print("Wrong password, try again!")

print("Access granted!")
```

#### Loop Control: break and continue

```python
# break - exit the loop completely
for i in range(10):
    if i == 5:
        break
    print(i)  # Prints 0, 1, 2, 3, 4

# continue - skip to next iteration
for i in range(10):
    if i % 2 == 0:
        continue
    print(i)  # Prints 1, 3, 5, 7, 9

# Practical example: finding a number
numbers = [2, 5, 8, 10, 15, 20]
target = 10

for num in numbers:
    if num == target:
        print(f"Found {target}!")
        break
    print(f"Checking {num}...")
else:
    print(f"{target} not found")  # Executes if loop completes without break
```

### Nested Loops

```python
# Multiplication table
for i in range(1, 4):
    for j in range(1, 4):
        result = i * j
        print(f"{i} × {j} = {result}")
    print("---")

# Pattern printing
for row in range(5):
    for col in range(row + 1):
        print("*", end="")
    print()  # New line after each row
```

### User Input and Validation

```python
# Basic input
name = input("What's your name? ")
print(f"Hello, {name}!")

# Input with type conversion
age = int(input("How old are you? "))
if age >= 18:
    print("You're an adult")

# Input validation
while True:
    try:
        age = int(input("Enter your age: "))
        if age < 0:
            print("Age cannot be negative!")
        elif age > 150:
            print("That's too old to be realistic!")
        else:
            break
    except ValueError:
        print("Please enter a valid number!")

print(f"Your age is {age}")
```

### Common Patterns

#### Menu System

```python
while True:
    print("\n=== Menu ===")
    print("1. Option A")
    print("2. Option B")
    print("3. Quit")

    choice = input("Choose an option: ")

    if choice == "1":
        print("You chose Option A")
    elif choice == "2":
        print("You chose Option B")
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")
```

#### Count and Accumulate

```python
# Counting
numbers = [1, 5, 3, 8, 2, 7, 4]
count_even = 0

for num in numbers:
    if num % 2 == 0:
        count_even += 1

print(f"Even numbers: {count_even}")

# Accumulating
total = 0
for num in numbers:
    total += num

average = total / len(numbers)
print(f"Average: {average}")
```

#### Finding Maximum/Minimum

```python
numbers = [3, 7, 2, 9, 1, 5]

# Finding maximum
max_num = numbers[0]
for num in numbers:
    if num > max_num:
        max_num = num

print(f"Maximum: {max_num}")

# Using built-in functions (more Pythonic)
print(f"Max: {max(numbers)}")
print(f"Min: {min(numbers)}")
```

## 🔧 Practice Exercises

### Exercise 1: Grade Calculator

Create a program that calculates letter grades based on numeric scores.

### Exercise 2: Number Guessing Game

Build a game where the computer picks a random number and the user guesses.

### Exercise 3: Password Validator

Create a password strength checker with multiple criteria.

### Exercise 4: Pattern Generator

Use nested loops to create various ASCII patterns.

### Exercise 5: Simple Calculator Menu

Build a calculator with a menu system for different operations.

## 🎯 Mini Project: Student Management System

Create a program that:

1. Allows adding student names and grades
2. Calculates class average
3. Finds highest and lowest grades
4. Displays grade distribution
5. Has a menu system for navigation

## 📚 Key Concepts to Remember

-   Indentation is crucial in Python - it defines code blocks
-   Use `elif` instead of multiple `if` statements when checking related conditions
-   `for` loops are for known iterations, `while` loops for unknown iterations
-   Always validate user input to prevent crashes
-   `break` exits loops, `continue` skips to next iteration
-   Nested loops multiply the number of iterations

## 🎮 Debugging Tips

-   Use `print()` statements to trace program flow
-   Check your indentation carefully
-   Test edge cases (empty input, very large numbers, etc.)
-   Use descriptive variable names in loops

## ✅ Module 3 Checklist

-   [ ] Can write if-elif-else statements correctly
-   [ ] Understand boolean logic and operators
-   [ ] Can use for loops with ranges and sequences
-   [ ] Can write while loops with proper termination
-   [ ] Know when to use break and continue
-   [ ] Can create nested loops and conditionals
-   [ ] Can handle and validate user input
-   [ ] Completed all exercises
-   [ ] Built the mini project

## 🚀 Next Steps

Move on to **Module 4: Functions & Scope** where you'll learn to organize your code into reusable blocks and understand how variables work in different parts of your program.

---

_Pro Tip: Draw flowcharts for complex logic before coding. It helps visualize the decision paths and loop structures!_
