# Module 8: Modules, Packages & Standard Library

## 🎯 Learning Objectives

By the end of this module, you will:

-   Create and use custom modules and packages
-   Understand Python's import system
-   Master the Python Standard Library
-   Organize code into maintainable structures
-   Use virtual environments effectively
-   Install and manage third-party packages with pip

## 📖 Theory

### What are Modules?

Modules are Python files containing code that can be imported and reused. They help organize code, prevent naming conflicts, and promote code reuse.

#### Creating a Simple Module

```python
# math_utils.py
def add(a, b):
    """Add two numbers."""
    return a + b

def multiply(a, b):
    """Multiply two numbers."""
    return a * b

PI = 3.14159

class Calculator:
    def __init__(self):
        self.history = []

    def calculate(self, operation, a, b):
        if operation == "add":
            result = add(a, b)
        elif operation == "multiply":
            result = multiply(a, b)
        else:
            raise ValueError("Unknown operation")

        self.history.append(f"{operation}({a}, {b}) = {result}")
        return result
```

#### Importing Modules

```python
# Different ways to import
import math_utils
result = math_utils.add(5, 3)

from math_utils import add, multiply
result = add(5, 3)

from math_utils import Calculator as Calc
calc = Calc()

import math_utils as mu
result = mu.multiply(4, 7)

# Import everything (use cautiously)
from math_utils import *
```

### Python Standard Library

Python comes with a rich standard library covering many common tasks.

#### Essential Standard Library Modules

**os - Operating System Interface**

```python
import os

# Current directory
current_dir = os.getcwd()

# Environment variables
home_dir = os.environ.get('HOME', 'Unknown')

# Path operations
path = os.path.join('folder', 'subfolder', 'file.txt')
exists = os.path.exists(path)

# Directory operations
os.makedirs('new_folder', exist_ok=True)
files = os.listdir('.')
```

**sys - System-specific Parameters**

```python
import sys

# Command line arguments
print(sys.argv)

# Python path
print(sys.path)

# Exit the program
sys.exit(0)

# Platform information
print(sys.platform)
```

**datetime - Date and Time**

```python
from datetime import datetime, date, timedelta

# Current date and time
now = datetime.now()
today = date.today()

# Creating specific dates
birthday = date(1990, 5, 15)
meeting = datetime(2024, 12, 25, 14, 30)

# Date arithmetic
tomorrow = today + timedelta(days=1)
next_week = now + timedelta(weeks=1)

# Formatting
formatted = now.strftime("%Y-%m-%d %H:%M:%S")
```

**random - Generate Random Numbers**

```python
import random

# Random integers
dice = random.randint(1, 6)
number = random.randrange(0, 100, 5)  # 0 to 95, step 5

# Random floats
probability = random.random()  # 0.0 to 1.0
temperature = random.uniform(20.0, 30.0)

# Random choices
colors = ['red', 'green', 'blue']
chosen_color = random.choice(colors)
sample = random.sample(colors, 2)  # 2 random items

# Shuffling
deck = list(range(52))
random.shuffle(deck)
```

**math - Mathematical Functions**

```python
import math

# Constants
print(math.pi)
print(math.e)

# Basic functions
sqrt_result = math.sqrt(16)
power_result = math.pow(2, 3)
log_result = math.log(10)

# Trigonometry
sin_result = math.sin(math.pi / 2)
cos_result = math.cos(0)

# Rounding
ceiling = math.ceil(4.3)    # 5
floor = math.floor(4.7)     # 4
```

### Creating Packages

Packages are directories containing multiple modules.

#### Package Structure

```
mypackage/
    __init__.py
    module1.py
    module2.py
    subpackage/
        __init__.py
        submodule.py
```

#### Example Package

```python
# mypackage/__init__.py
"""A sample package for demonstration."""

__version__ = "1.0.0"
__author__ = "Your Name"

# Import commonly used items
from .module1 import important_function
from .module2 import UsefulClass

# mypackage/module1.py
def important_function():
    return "This is important!"

def helper_function():
    return "This helps!"

# mypackage/module2.py
class UsefulClass:
    def __init__(self, value):
        self.value = value

    def process(self):
        return f"Processing {self.value}"

# mypackage/subpackage/__init__.py
from .submodule import advanced_feature

# mypackage/subpackage/submodule.py
def advanced_feature():
    return "Advanced functionality"
```

#### Using the Package

```python
# Import the package
import mypackage
print(mypackage.__version__)

# Import specific items
from mypackage import important_function, UsefulClass
result = important_function()
obj = UsefulClass("data")

# Import from subpackage
from mypackage.subpackage import advanced_feature
feature = advanced_feature()
```

### Virtual Environments

Virtual environments create isolated Python environments for projects.

#### Creating and Using Virtual Environments

```bash
# Create virtual environment
python -m venv myproject_env

# Activate (Windows)
myproject_env\Scripts\activate

# Activate (Mac/Linux)
source myproject_env/bin/activate

# Install packages
pip install requests pandas flask

# Save dependencies
pip freeze > requirements.txt

# Install from requirements
pip install -r requirements.txt

# Deactivate
deactivate
```

### Package Management with pip

pip is Python's package installer.

```bash
# Install packages
pip install package_name
pip install package_name==1.2.3  # Specific version
pip install package_name>=1.0.0  # Minimum version

# Upgrade packages
pip install --upgrade package_name

# Uninstall packages
pip uninstall package_name

# List installed packages
pip list

# Show package information
pip show package_name

# Search packages
pip search search_term
```

### More Standard Library Modules

**collections - Specialized Container Types**

```python
from collections import Counter, defaultdict, namedtuple

# Counter - count occurrences
text = "hello world"
letter_count = Counter(text)
print(letter_count.most_common(3))

# defaultdict - dictionary with default values
dd = defaultdict(list)
dd['key1'].append('value1')  # No KeyError

# namedtuple - lightweight object type
Point = namedtuple('Point', ['x', 'y'])
p = Point(10, 20)
print(p.x, p.y)
```

**itertools - Iterator Functions**

```python
import itertools

# Infinite iterators
counter = itertools.count(start=0, step=2)  # 0, 2, 4, 6...
repeater = itertools.repeat('hello', 3)     # 'hello', 'hello', 'hello'

# Finite iterators
letters = ['a', 'b', 'c']
numbers = [1, 2, 3]
combined = list(itertools.chain(letters, numbers))  # ['a', 'b', 'c', 1, 2, 3]

# Combinations and permutations
items = ['A', 'B', 'C']
combinations = list(itertools.combinations(items, 2))  # [('A', 'B'), ('A', 'C'), ('B', 'C')]
permutations = list(itertools.permutations(items, 2))  # [('A', 'B'), ('A', 'C'), ...]
```

**pathlib - Object-oriented Path Handling**

```python
from pathlib import Path

# Create paths
current_dir = Path.cwd()
home_dir = Path.home()
file_path = Path('data') / 'files' / 'example.txt'

# Path properties
print(file_path.name)        # example.txt
print(file_path.suffix)      # .txt
print(file_path.parent)      # data/files
print(file_path.stem)        # example

# Path operations
if file_path.exists():
    content = file_path.read_text()

# Create directories
(Path('output') / 'results').mkdir(parents=True, exist_ok=True)

# Glob patterns
py_files = list(Path('.').glob('*.py'))
all_files = list(Path('.').rglob('*'))  # Recursive
```

**re - Regular Expressions**

```python
import re

# Basic pattern matching
text = "Contact us at support@email.com or help@company.org"
emails = re.findall(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', text)

# Search and replace
phone = "Call us at (555) 123-4567"
formatted = re.sub(r'\((\d{3})\) (\d{3})-(\d{4})', r'\1-\2-\3', phone)

# Validation
def is_valid_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None
```

### Module and Package Best Practices

1. **Use descriptive names** for modules and packages
2. **Keep modules focused** on a single responsibility
3. **Use `__init__.py`** to control package imports
4. **Document your modules** with docstrings
5. **Follow PEP 8** naming conventions
6. **Use virtual environments** for projects
7. **Pin dependency versions** in requirements.txt

### Creating Distributable Packages

#### setup.py Example

```python
from setuptools import setup, find_packages

setup(
    name="mypackage",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="A sample Python package",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/mypackage",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.6',
    install_requires=[
        "requests>=2.20.0",
        "numpy>=1.15.0",
    ],
)
```

## 🔧 Practice Exercises

### Exercise 1: Utility Module

Create a module with useful utility functions (string processing, file operations, etc.).

### Exercise 2: Configuration Package

Build a package for handling application configuration in multiple formats.

### Exercise 3: Data Processing Pipeline

Create a package with modules for different data processing stages.

### Exercise 4: Web Scraping Toolkit

Build a package with modules for web scraping, data extraction, and storage.

### Exercise 5: Testing Framework

Create a simple testing framework using modules and packages.

## 🎯 Mini Project: Personal Productivity Suite

Create a productivity package with:

1. Task management module
2. Time tracking module
3. Note-taking module
4. Report generation module
5. Configuration management
6. Command-line interface
7. Proper package structure and documentation

## ✅ Module 8 Checklist

-   [ ] Can create and import custom modules
-   [ ] Understand package structure and `__init__.py`
-   [ ] Know essential standard library modules
-   [ ] Can use virtual environments effectively
-   [ ] Understand pip and package management
-   [ ] Can organize code into maintainable structures
-   [ ] Completed all exercises
-   [ ] Built the productivity suite

## 🚀 Next Steps

Advance to **Module 9: Advanced OOP & Design Patterns** where you'll learn sophisticated object-oriented techniques and proven design patterns for complex applications.

---

_Organization Tip: Good code organization is like a well-organized library - everything has its place and can be easily found when needed!_
