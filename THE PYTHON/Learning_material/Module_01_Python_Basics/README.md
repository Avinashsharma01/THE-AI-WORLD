# Module 1: Python Basics & Environment Setup

## 🎯 Learning Objectives

By the end of this module, you will:

-   Understand what Python is and why it's popular
-   Set up Python development environment
-   Write and run your first Python program
-   Understand Python syntax basics
-   Use the Python interactive shell (REPL)
-   Work with comments and documentation

## 📖 Theory

### What is Python?

Python is a high-level, interpreted programming language known for:

-   **Readability**: Code that looks like English
-   **Simplicity**: Easy to learn and use
-   **Versatility**: Used in web development, data science, AI, automation, and more
-   **Large Community**: Extensive libraries and community support

### Why Choose Python?

1. **Beginner-friendly**: Simple syntax and structure
2. **Powerful**: Can handle complex tasks
3. **Cross-platform**: Runs on Windows, Mac, Linux
4. **Open Source**: Free to use and modify
5. **High Demand**: Popular in job market

### Python Philosophy (The Zen of Python)

-   Beautiful is better than ugly
-   Explicit is better than implicit
-   Simple is better than complex
-   Readability counts
-   There should be one obvious way to do it

## 🛠️ Environment Setup

### Step 1: Install Python

1. Visit https://python.org/downloads
2. Download Python 3.11+ (latest stable version)
3. During installation, check "Add Python to PATH"
4. Verify installation by opening command prompt and typing: `python --version`

### Step 2: Choose an IDE/Editor

**Recommended for beginners**: VS Code

-   Free and lightweight
-   Excellent Python extension
-   Built-in terminal
-   Debugging support

**Other options**:

-   PyCharm (Professional IDE)
-   IDLE (comes with Python)
-   Sublime Text
-   Vim/Neovim

### Step 3: Install VS Code Python Extension

1. Open VS Code
2. Go to Extensions (Ctrl+Shift+X)
3. Search for "Python" by Microsoft
4. Install the extension

## 💡 Your First Python Program

### Using the Interactive Shell (REPL)

The REPL (Read-Eval-Print Loop) is perfect for testing code quickly.

```python
# Open command prompt and type 'python'
>>> print("Hello, World!")
Hello, World!
>>> 2 + 3
5
>>> "Python" + " is awesome!"
'Python is awesome!'
```

### Creating a Python File

Create a file named `hello.py`:

```python
# This is a comment - it's ignored by Python
print("Hello, World!")
print("Welcome to Python programming!")

# You can also use single quotes
print('Python is fun!')
```

To run: `python hello.py`

## 📝 Python Syntax Basics

### Comments

```python
# This is a single-line comment

"""
This is a multi-line comment
or docstring. It can span
multiple lines.
"""

'''
You can also use single quotes
for multi-line comments
'''
```

### Basic Print Statement

```python
print("Hello")          # String
print(42)               # Number
print("Age:", 25)       # Multiple values
print("Hello", "World") # Multiple strings
```

### Python Indentation

Unlike other languages that use braces {}, Python uses indentation:

```python
# Correct indentation
if True:
    print("This is indented")
    print("This too")

# Incorrect - will cause IndentationError
if True:
print("This will cause an error")
```

### Case Sensitivity

Python is case-sensitive:

```python
name = "Alice"
Name = "Bob"    # Different variable
NAME = "Charlie"  # Also different

print(name)  # Alice
print(Name)  # Bob
print(NAME)  # Charlie
```

## 🔧 Practice Exercises

Complete these exercises in the `exercises/` folder.

### Exercise 1: Environment Check

Create a file `environment_check.py` that prints:

-   Python version
-   Current date and time
-   A welcome message

### Exercise 2: Personal Introduction

Create `introduction.py` that prints:

-   Your name
-   Your age
-   Why you want to learn Python
-   Your programming goals

### Exercise 3: Basic Calculator

Create `calculator.py` that:

-   Prints two numbers
-   Shows their sum, difference, product, and quotient
-   Uses comments to explain each operation

## 🎯 Mini Project: ASCII Art Generator

Create a program that displays your name in ASCII art using print statements.

Example:

```
*     *  *****  *      *      *****
*     *  *      *      *      *   *
*******  ****   *      *      *   *
*     *  *      *      *      *   *
*     *  *****  *****  *****  *****
```

## 📚 Additional Resources

### Online Resources

-   [Python.org Official Tutorial](https://docs.python.org/3/tutorial/)
-   [Python PEP 8 Style Guide](https://pep8.org/)
-   [Real Python](https://realpython.com/)

### Books

-   "Python Crash Course" by Eric Matthes
-   "Automate the Boring Stuff with Python" by Al Sweigart

## ✅ Module 1 Checklist

-   [ ] Python installed and working
-   [ ] VS Code set up with Python extension
-   [ ] Can run Python interactively
-   [ ] Can create and run Python files
-   [ ] Understand basic syntax rules
-   [ ] Completed all exercises
-   [ ] Built the ASCII art project

## 🚀 Next Steps

Once you've completed this module, proceed to **Module 2: Variables, Data Types & Operators** where you'll learn about storing and manipulating data in Python.

---

_Remember: Programming is like learning a new language. Practice regularly, be patient with yourself, and don't be afraid to experiment!_
