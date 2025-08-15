# Module 6: File Handling & Exception Management

## 🎯 Learning Objectives

By the end of this module, you will:

-   Read from and write to files in various formats
-   Handle different file types (text, CSV, JSON)
-   Understand file paths and directory operations
-   Master exception handling with try-except blocks
-   Create robust programs that handle errors gracefully
-   Work with context managers for resource management

## 📖 Theory

### File Handling Basics

Files are essential for data persistence - storing and retrieving information between program runs.

#### Opening and Closing Files

```python
# Basic file operations
file = open("example.txt", "r")  # Open for reading
content = file.read()
file.close()  # Always close files!

# Better approach - using context manager
with open("example.txt", "r") as file:
    content = file.read()
# File automatically closed when exiting the 'with' block
```

#### File Modes

```python
# Common file modes
"r"   # Read (default)
"w"   # Write (overwrites existing file)
"a"   # Append (adds to end of file)
"x"   # Exclusive creation (fails if file exists)
"r+"  # Read and write
"rb"  # Read binary
"wb"  # Write binary
```

### Reading Files

#### Reading Entire File

```python
# Read all content at once
with open("data.txt", "r") as file:
    content = file.read()
    print(content)

# Read all lines into a list
with open("data.txt", "r") as file:
    lines = file.readlines()
    for line in lines:
        print(line.strip())  # strip() removes newline characters
```

#### Reading Line by Line

```python
# Memory-efficient for large files
with open("large_file.txt", "r") as file:
    for line in file:
        print(line.strip())

# Read one line at a time
with open("data.txt", "r") as file:
    first_line = file.readline()
    second_line = file.readline()
```

### Writing Files

#### Writing Text

```python
# Write to file (overwrites existing content)
with open("output.txt", "w") as file:
    file.write("Hello, World!\n")
    file.write("This is a new line.\n")

# Write multiple lines
lines = ["Line 1\n", "Line 2\n", "Line 3\n"]
with open("output.txt", "w") as file:
    file.writelines(lines)

# Append to file
with open("log.txt", "a") as file:
    file.write("New log entry\n")
```

#### Writing with Print

```python
# Using print function to write to file
with open("output.txt", "w") as file:
    print("Hello, World!", file=file)
    print("This is easier!", file=file)
```

### Working with File Paths

#### Path Operations

```python
import os
from pathlib import Path

# Current working directory
current_dir = os.getcwd()
print(current_dir)

# Join paths safely
file_path = os.path.join("data", "files", "example.txt")

# Using pathlib (modern approach)
path = Path("data") / "files" / "example.txt"
print(path.exists())
print(path.is_file())
print(path.parent)
print(path.name)
print(path.suffix)  # file extension
```

#### Directory Operations

```python
import os

# List directory contents
files = os.listdir(".")
for file in files:
    print(file)

# Create directory
os.makedirs("new_folder/subfolder", exist_ok=True)

# Check if path exists
if os.path.exists("data.txt"):
    print("File exists")

# Get file information
import os.path
size = os.path.getsize("data.txt")
modified_time = os.path.getmtime("data.txt")
```

### Working with CSV Files

CSV (Comma-Separated Values) files are common for data storage.

```python
import csv

# Reading CSV files
with open("data.csv", "r") as file:
    csv_reader = csv.reader(file)
    header = next(csv_reader)  # Skip header row
    for row in csv_reader:
        print(row)

# Reading CSV with DictReader
with open("employees.csv", "r") as file:
    csv_reader = csv.DictReader(file)
    for row in csv_reader:
        print(f"Name: {row['name']}, Age: {row['age']}")

# Writing CSV files
data = [
    ["Name", "Age", "City"],
    ["Alice", "25", "New York"],
    ["Bob", "30", "London"]
]

with open("output.csv", "w", newline="") as file:
    csv_writer = csv.writer(file)
    csv_writer.writerows(data)

# Writing with DictWriter
employees = [
    {"name": "Alice", "age": 25, "city": "New York"},
    {"name": "Bob", "age": 30, "city": "London"}
]

with open("employees.csv", "w", newline="") as file:
    fieldnames = ["name", "age", "city"]
    csv_writer = csv.DictWriter(file, fieldnames=fieldnames)
    csv_writer.writeheader()
    csv_writer.writerows(employees)
```

### Working with JSON Files

JSON is perfect for structured data and APIs.

```python
import json

# Reading JSON
with open("data.json", "r") as file:
    data = json.load(file)
    print(data)

# Writing JSON
data = {
    "name": "Alice",
    "age": 25,
    "hobbies": ["reading", "swimming"],
    "address": {
        "city": "New York",
        "zipcode": "10001"
    }
}

with open("person.json", "w") as file:
    json.dump(data, file, indent=2)

# JSON string operations
json_string = json.dumps(data, indent=2)
parsed_data = json.loads(json_string)
```

### Exception Handling

Exceptions are errors that occur during program execution. Proper handling prevents crashes.

#### Basic Exception Handling

```python
try:
    # Code that might raise an exception
    number = int(input("Enter a number: "))
    result = 10 / number
    print(f"Result: {result}")
except ValueError:
    print("Invalid input! Please enter a number.")
except ZeroDivisionError:
    print("Cannot divide by zero!")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
```

#### Exception Handling with Files

```python
try:
    with open("nonexistent.txt", "r") as file:
        content = file.read()
except FileNotFoundError:
    print("File not found!")
except PermissionError:
    print("Permission denied!")
except Exception as e:
    print(f"Error reading file: {e}")
```

#### The else and finally Clauses

```python
try:
    file = open("data.txt", "r")
    data = file.read()
except FileNotFoundError:
    print("File not found")
else:
    # Executes if no exception occurred
    print("File read successfully")
    print(f"Data length: {len(data)}")
finally:
    # Always executes, regardless of exceptions
    try:
        file.close()
        print("File closed")
    except:
        pass
```

#### Raising Custom Exceptions

```python
def validate_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    if age > 150:
        raise ValueError("Age seems unrealistic")
    return True

try:
    age = -5
    validate_age(age)
except ValueError as e:
    print(f"Validation error: {e}")
```

### File Processing Patterns

#### Processing Large Files

```python
def process_large_file(filename):
    try:
        with open(filename, "r") as file:
            line_count = 0
            word_count = 0

            for line in file:
                line_count += 1
                words = line.split()
                word_count += len(words)

                # Process line by line to save memory
                if line_count % 1000 == 0:
                    print(f"Processed {line_count} lines...")

        print(f"Total lines: {line_count}")
        print(f"Total words: {word_count}")

    except FileNotFoundError:
        print(f"File {filename} not found")
    except Exception as e:
        print(f"Error processing file: {e}")
```

#### Backup and Recovery

```python
import shutil
from datetime import datetime

def backup_file(filename):
    try:
        # Create backup with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_name = f"{filename}.backup_{timestamp}"
        shutil.copy2(filename, backup_name)
        print(f"Backup created: {backup_name}")
        return backup_name
    except Exception as e:
        print(f"Backup failed: {e}")
        return None

def safe_file_operation(filename, operation):
    backup_name = backup_file(filename)
    try:
        operation(filename)
        print("Operation completed successfully")
    except Exception as e:
        print(f"Operation failed: {e}")
        if backup_name:
            shutil.copy2(backup_name, filename)
            print("File restored from backup")
```

### Context Managers

Context managers ensure proper resource cleanup.

```python
# Custom context manager
class FileManager:
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None

    def __enter__(self):
        print(f"Opening {self.filename}")
        self.file = open(self.filename, self.mode)
        return self.file

    def __exit__(self, exc_type, exc_value, traceback):
        print(f"Closing {self.filename}")
        if self.file:
            self.file.close()

# Usage
with FileManager("test.txt", "w") as file:
    file.write("Hello, World!")

# Using contextlib
from contextlib import contextmanager

@contextmanager
def managed_file(filename, mode):
    try:
        print(f"Opening {filename}")
        file = open(filename, mode)
        yield file
    finally:
        print(f"Closing {filename}")
        file.close()
```

### Best Practices

1. **Always use context managers** (`with` statement) for file operations
2. **Handle specific exceptions** rather than catching all exceptions
3. **Validate input** before processing
4. **Use appropriate file modes** for your needs
5. **Consider memory usage** when processing large files
6. **Create backups** before modifying important files
7. **Use pathlib** for modern path operations

## 🔧 Practice Exercises

### Exercise 1: Log File Analyzer

Create a program that analyzes log files and extracts useful information.

### Exercise 2: CSV Data Processor

Build a tool to read, process, and write CSV data with error handling.

### Exercise 3: Configuration Manager

Create a system to read and write configuration files in JSON format.

### Exercise 4: File Organizer

Build a utility to organize files in directories based on their extensions.

### Exercise 5: Data Backup System

Implement a backup system with error recovery capabilities.

## 🎯 Mini Project: Personal Finance Tracker

Create a comprehensive finance tracking system that:

1. Reads transaction data from CSV files
2. Handles various input formats and errors gracefully
3. Generates reports in multiple formats (CSV, JSON, text)
4. Maintains data integrity with backup mechanisms
5. Provides a command-line interface for data management

## 📚 Key Concepts to Remember

-   Always use `with` statements for file operations
-   Handle exceptions specifically rather than generically
-   Understand different file modes and when to use them
-   CSV and JSON are common data exchange formats
-   Large files should be processed line-by-line
-   Context managers ensure proper resource cleanup
-   Backup important data before modifications

## ✅ Module 6 Checklist

-   [ ] Can read and write text files effectively
-   [ ] Understand file modes and when to use them
-   [ ] Can work with CSV and JSON formats
-   [ ] Master exception handling patterns
-   [ ] Can handle file paths and directories
-   [ ] Understand context managers
-   [ ] Completed all exercises
-   [ ] Built the finance tracker project

## 🚀 Next Steps

Move on to **Module 7: Object-Oriented Programming (OOP)** where you'll learn to organize code using classes and objects, a fundamental paradigm for building complex applications.

---

_Error Handling Tip: Good error handling is not about avoiding all errors, but about failing gracefully and providing useful feedback to users!_
