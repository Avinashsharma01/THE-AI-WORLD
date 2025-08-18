# Module 5: Data Structures (Lists, Tuples, Sets, Dictionaries)


## 🎯 Learning Objectives

By the end of this module, you will:

-   Master Python's built-in data structures: lists, tuples, sets, and dictionaries
-   Understand when to use each data structure
-   Perform common operations on collections
-   Use list comprehensions for efficient data processing
-   Work with nested data structures
-   Apply data structure methods effectively

## 📖 Theory

### Overview of Python Data Structures

Python provides four main built-in data structures, each with unique characteristics:

| Data Structure | Ordered | Mutable | Duplicates | Syntax             |
| -------------- | ------- | ------- | ---------- | ------------------ |
| **List**       | Yes     | Yes     | Yes        | `[1, 2, 3]`        |
| **Tuple**      | Yes     | No      | Yes        | `(1, 2, 3)`        |
| **Set**        | No      | Yes     | No         | `{1, 2, 3}`        |
| **Dictionary** | Yes\*   | Yes     | No (keys)  | `{'a': 1, 'b': 2}` |

\*Ordered since Python 3.7

### Lists - Dynamic Arrays

Lists are ordered, mutable collections that can store different data types.

#### Creating Lists

```python
# Empty list
empty_list = []
numbers = list()

# List with values
fruits = ["apple", "banana", "orange"]
mixed = [1, "hello", 3.14, True]
nested = [[1, 2], [3, 4], [5, 6]]
```

#### List Operations

```python
fruits = ["apple", "banana", "orange"]

# Accessing elements
print(fruits[0])        # apple (first element)
print(fruits[-1])       # orange (last element)
print(fruits[1:3])      # ['banana', 'orange'] (slicing)

# Adding elements
fruits.append("grape")           # Add to end
fruits.insert(1, "mango")       # Insert at index 1
fruits.extend(["kiwi", "peach"]) # Add multiple items

# Removing elements
fruits.remove("banana")    # Remove by value
popped = fruits.pop()      # Remove and return last item
popped = fruits.pop(0)     # Remove and return item at index 0
del fruits[1]              # Delete by index

# Other operations
fruits.sort()                    # Sort in place
fruits.reverse()                 # Reverse in place
count = fruits.count("apple")    # Count occurrences
index = fruits.index("orange")   # Find index of element
```

#### List Comprehensions

```python
# Basic list comprehension
numbers = [1, 2, 3, 4, 5]
squares = [x**2 for x in numbers]        # [1, 4, 9, 16, 25]

# With condition
evens = [x for x in numbers if x % 2 == 0]  # [2, 4]

# With transformation and condition
even_squares = [x**2 for x in numbers if x % 2 == 0]  # [4, 16]

# Nested comprehension
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened = [num for row in matrix for num in row]  # [1,2,3,4,5,6,7,8,9]
```

### Tuples - Immutable Sequences

Tuples are ordered, immutable collections ideal for fixed data.

#### Creating and Using Tuples

```python
# Creating tuples
point = (10, 20)
colors = ("red", "green", "blue")
single_item = (42,)  # Note the comma for single-item tuple
empty_tuple = ()

# Accessing elements (same as lists)
x, y = point           # Tuple unpacking
first_color = colors[0]

# Tuple methods
count = colors.count("red")
index = colors.index("green")

# Use cases
def get_name_age():
    return "Alice", 25

name, age = get_name_age()  # Multiple return values

# Tuples as dictionary keys (immutable)
coordinates = {(0, 0): "origin", (1, 1): "point1"}
```

### Sets - Unique Collections

Sets store unique elements and are great for mathematical operations.

#### Creating and Using Sets

```python
# Creating sets
numbers = {1, 2, 3, 4, 5}
empty_set = set()  # Note: {} creates an empty dict, not set
from_list = set([1, 2, 2, 3, 3])  # {1, 2, 3} - duplicates removed

# Adding and removing
numbers.add(6)
numbers.update([7, 8, 9])
numbers.remove(1)      # Raises error if not found
numbers.discard(10)    # No error if not found

# Set operations
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

union = set1 | set2              # {1, 2, 3, 4, 5, 6}
intersection = set1 & set2        # {3, 4}
difference = set1 - set2          # {1, 2}
symmetric_diff = set1 ^ set2      # {1, 2, 5, 6}

# Checking membership
is_member = 3 in set1            # True
is_subset = {1, 2}.issubset(set1)  # True
```

### Dictionaries - Key-Value Pairs

Dictionaries store data as key-value pairs, providing fast lookups.

#### Creating and Using Dictionaries

```python
# Creating dictionaries
student = {"name": "Alice", "age": 20, "grade": "A"}
empty_dict = {}
from_pairs = dict([("a", 1), ("b", 2)])

# Accessing and modifying
name = student["name"]           # Get value by key
age = student.get("age", 0)      # Get with default value
student["major"] = "Computer Science"  # Add new key-value
student["age"] = 21              # Update existing value

# Dictionary methods
keys = student.keys()            # dict_keys(['name', 'age', 'grade', 'major'])
values = student.values()        # dict_values(['Alice', 21, 'A', 'Computer Science'])
items = student.items()          # dict_items([('name', 'Alice'), ...])

# Removing items
del student["grade"]
major = student.pop("major", "Unknown")

# Iterating through dictionaries
for key in student:
    print(f"{key}: {student[key]}")

for key, value in student.items():
    print(f"{key}: {value}")
```

#### Dictionary Comprehensions

```python
# Basic dictionary comprehension
numbers = [1, 2, 3, 4, 5]
squares_dict = {x: x**2 for x in numbers}  # {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# With condition
even_squares = {x: x**2 for x in numbers if x % 2 == 0}  # {2: 4, 4: 16}

# From existing dictionary
prices = {"apple": 1.0, "banana": 0.5, "orange": 0.8}
expensive = {fruit: price for fruit, price in prices.items() if price > 0.6}
```

### Nested Data Structures

Real-world data often requires nested structures.

```python
# List of dictionaries (common pattern)
students = [
    {"name": "Alice", "age": 20, "grades": [85, 92, 78]},
    {"name": "Bob", "age": 19, "grades": [90, 87, 93]},
    {"name": "Charlie", "age": 21, "grades": [76, 85, 82]}
]

# Accessing nested data
alice_first_grade = students[0]["grades"][0]  # 85

# Dictionary with lists
inventory = {
    "fruits": ["apple", "banana", "orange"],
    "vegetables": ["carrot", "broccoli", "spinach"],
    "dairy": ["milk", "cheese", "yogurt"]
}

# Nested dictionary
company = {
    "employees": {
        "engineering": ["Alice", "Bob"],
        "marketing": ["Charlie", "Diana"]
    },
    "locations": {
        "headquarters": "New York",
        "branches": ["London", "Tokyo"]
    }
}
```

### Common Patterns and Algorithms

#### Counting Items

```python
# Count word frequency
text = "python is great python is fun python rocks"
words = text.split()
word_count = {}

for word in words:
    word_count[word] = word_count.get(word, 0) + 1

# Using collections.Counter (more Pythonic)
from collections import Counter
word_count = Counter(words)
```

#### Grouping Data

```python
# Group students by grade
students = [
    {"name": "Alice", "grade": "A"},
    {"name": "Bob", "grade": "B"},
    {"name": "Charlie", "grade": "A"},
    {"name": "Diana", "grade": "B"}
]

groups = {}
for student in students:
    grade = student["grade"]
    if grade not in groups:
        groups[grade] = []
    groups[grade].append(student["name"])

# Result: {'A': ['Alice', 'Charlie'], 'B': ['Bob', 'Diana']}
```

#### Finding Items

```python
# Find students with high grades
high_achievers = [student for student in students
                 if max(student["grades"]) >= 90]

# Find maximum/minimum
prices = {"apple": 1.0, "banana": 0.5, "orange": 0.8}
cheapest = min(prices, key=prices.get)      # "banana"
most_expensive = max(prices, key=prices.get)  # "apple"
```

### Performance Considerations

| Operation       | List | Tuple | Set  | Dict |
| --------------- | ---- | ----- | ---- | ---- |
| Access by index | O(1) | O(1)  | N/A  | N/A  |
| Access by key   | N/A  | N/A   | N/A  | O(1) |
| Search          | O(n) | O(n)  | O(1) | O(1) |
| Insert/Delete   | O(n) | N/A   | O(1) | O(1) |
| Append          | O(1) | N/A   | O(1) | O(1) |

### Best Practices

1. **Choose the right data structure**:

    - Lists: When order matters and you need mutability
    - Tuples: For immutable sequences, coordinates, database records
    - Sets: For unique items and set operations
    - Dictionaries: For key-value relationships and fast lookups

2. **Use comprehensions** when appropriate for cleaner code

3. **Consider memory usage** - tuples use less memory than lists

4. **Use sets for membership testing** instead of lists when possible

## 🔧 Practice Exercises

### Exercise 1: Student Grade Manager

Create a system to manage student grades using various data structures.

### Exercise 2: Inventory Management

Build an inventory system using dictionaries and lists.

### Exercise 3: Data Analysis

Process and analyze data using list comprehensions and dictionary operations.

### Exercise 4: Set Operations

Implement mathematical set operations for data comparison.

### Exercise 5: Nested Data Explorer

Work with complex nested data structures.

## 🎯 Mini Project: Contact Management System

Create a comprehensive contact management system that:

1. Stores contacts using dictionaries
2. Organizes contacts into groups
3. Searches contacts by various criteria
4. Exports/imports contact data
5. Handles duplicate detection using sets

## 📚 Key Concepts to Remember

-   Lists are mutable and ordered - use for changing sequences
-   Tuples are immutable and ordered - use for fixed data
-   Sets contain unique elements - use for deduplication and set operations
-   Dictionaries provide key-value mapping - use for fast lookups
-   List comprehensions provide concise data processing
-   Choose data structures based on your specific needs

## ✅ Module 5 Checklist

-   [ ] Understand when to use each data structure
-   [ ] Can perform operations on lists, tuples, sets, and dictionaries
-   [ ] Can write effective list comprehensions
-   [ ] Can work with nested data structures
-   [ ] Understand performance implications
-   [ ] Completed all exercises
-   [ ] Built the contact management project

## 🚀 Next Steps

Continue to **Module 6: File Handling & Exception Management** where you'll learn to work with files and handle errors gracefully in your programs.

---

_Practice Tip: Try converting between different data structures to understand their unique properties. For example, convert a list to a set to remove duplicates, then back to a list!_
