# Python Most Used Methods - Quick Reference

A concise reference of the most commonly used Python built-in functions, methods, and standard library functions with short definitions.

## Built-in Functions

| Function        | Definition                   |
| --------------- | ---------------------------- |
| `print(value)`  | Print value to console       |
| `input(prompt)` | Get user input from console  |
| `len(obj)`      | Return length of object      |
| `type(obj)`     | Return type of object        |
| `str(obj)`      | Convert object to string     |
| `int(obj)`      | Convert object to integer    |
| `float(obj)`    | Convert object to float      |
| `bool(obj)`     | Convert object to boolean    |
| `list(obj)`     | Convert object to list       |
| `tuple(obj)`    | Convert object to tuple      |
| `dict(obj)`     | Convert object to dictionary |
| `set(obj)`      | Convert object to set        |

## Type Checking and Conversion

| Function                      | Definition                          |
| ----------------------------- | ----------------------------------- |
| `isinstance(obj, type)`       | Check if object is instance of type |
| `hasattr(obj, attr)`          | Check if object has attribute       |
| `getattr(obj, attr, default)` | Get attribute value                 |
| `setattr(obj, attr, value)`   | Set attribute value                 |
| `delattr(obj, attr)`          | Delete attribute                    |
| `callable(obj)`               | Check if object is callable         |
| `id(obj)`                     | Return unique identifier of object  |

## Mathematical Functions

| Function        | Definition                    |
| --------------- | ----------------------------- |
| `abs(x)`        | Return absolute value         |
| `round(x, n)`   | Round to n decimal places     |
| `min(iterable)` | Return minimum value          |
| `max(iterable)` | Return maximum value          |
| `sum(iterable)` | Return sum of values          |
| `pow(x, y)`     | Return x to the power of y    |
| `divmod(x, y)`  | Return quotient and remainder |

## Iteration and Sequences

| Function                   | Definition                           |
| -------------------------- | ------------------------------------ |
| `range(start, stop, step)` | Generate sequence of numbers         |
| `enumerate(iterable)`      | Return indexed pairs                 |
| `zip(*iterables)`          | Combine multiple iterables           |
| `map(func, iterable)`      | Apply function to each item          |
| `filter(func, iterable)`   | Filter items based on function       |
| `all(iterable)`            | Return True if all elements are true |
| `any(iterable)`            | Return True if any element is true   |
| `sorted(iterable)`         | Return sorted list                   |
| `reversed(iterable)`       | Return reversed iterator             |

## Input/Output Functions

| Function                 | Definition                       |
| ------------------------ | -------------------------------- |
| `open(file, mode)`       | Open file and return file object |
| `print(*args, sep, end)` | Print arguments to stdout        |
| `input(prompt)`          | Read line from stdin             |

## String Methods

| Method                   | Definition                               |
| ------------------------ | ---------------------------------------- |
| `str.upper()`            | Convert to uppercase                     |
| `str.lower()`            | Convert to lowercase                     |
| `str.title()`            | Convert to title case                    |
| `str.capitalize()`       | Capitalize first letter                  |
| `str.strip()`            | Remove leading/trailing whitespace       |
| `str.lstrip()`           | Remove leading whitespace                |
| `str.rstrip()`           | Remove trailing whitespace               |
| `str.replace(old, new)`  | Replace substring                        |
| `str.split(delimiter)`   | Split into list                          |
| `str.join(iterable)`     | Join iterable with string                |
| `str.find(substring)`    | Find index of substring                  |
| `str.count(substring)`   | Count occurrences of substring           |
| `str.startswith(prefix)` | Check if starts with prefix              |
| `str.endswith(suffix)`   | Check if ends with suffix                |
| `str.isdigit()`          | Check if all characters are digits       |
| `str.isalpha()`          | Check if all characters are alphabetic   |
| `str.isalnum()`          | Check if all characters are alphanumeric |
| `str.isupper()`          | Check if all characters are uppercase    |
| `str.islower()`          | Check if all characters are lowercase    |

## List Methods

| Method                     | Definition                      |
| -------------------------- | ------------------------------- |
| `list.append(item)`        | Add item to end                 |
| `list.extend(iterable)`    | Add all items from iterable     |
| `list.insert(index, item)` | Insert item at index            |
| `list.remove(item)`        | Remove first occurrence of item |
| `list.pop(index)`          | Remove and return item at index |
| `list.clear()`             | Remove all items                |
| `list.index(item)`         | Find index of item              |
| `list.count(item)`         | Count occurrences of item       |
| `list.sort(key, reverse)`  | Sort list in place              |
| `list.reverse()`           | Reverse list in place           |
| `list.copy()`              | Create shallow copy             |

## Dictionary Methods

| Method                          | Definition                  |
| ------------------------------- | --------------------------- |
| `dict.get(key, default)`        | Get value with default      |
| `dict.keys()`                   | Get all keys                |
| `dict.values()`                 | Get all values              |
| `dict.items()`                  | Get key-value pairs         |
| `dict.pop(key, default)`        | Remove and return value     |
| `dict.popitem()`                | Remove and return last item |
| `dict.clear()`                  | Remove all items            |
| `dict.update(other)`            | Update with another dict    |
| `dict.copy()`                   | Create shallow copy         |
| `dict.setdefault(key, default)` | Get or set default value    |

## Set Methods

| Method                            | Definition                              |
| --------------------------------- | --------------------------------------- |
| `set.add(item)`                   | Add item to set                         |
| `set.remove(item)`                | Remove item (raises error if not found) |
| `set.discard(item)`               | Remove item (no error if not found)     |
| `set.pop()`                       | Remove and return arbitrary item        |
| `set.clear()`                     | Remove all items                        |
| `set.copy()`                      | Create shallow copy                     |
| `set.union(other)`                | Return union of sets                    |
| `set.intersection(other)`         | Return intersection of sets             |
| `set.difference(other)`           | Return difference of sets               |
| `set.symmetric_difference(other)` | Return symmetric difference             |
| `set.issubset(other)`             | Check if subset of other                |
| `set.issuperset(other)`           | Check if superset of other              |

## File Object Methods

| Method                   | Definition                   |
| ------------------------ | ---------------------------- |
| `file.read(size)`        | Read up to size characters   |
| `file.readline()`        | Read one line                |
| `file.readlines()`       | Read all lines into list     |
| `file.write(string)`     | Write string to file         |
| `file.writelines(lines)` | Write list of lines          |
| `file.close()`           | Close file                   |
| `file.flush()`           | Flush internal buffer        |
| `file.seek(offset)`      | Change file position         |
| `file.tell()`            | Return current file position |

## Exception Handling

| Statement/Function   | Definition               |
| -------------------- | ------------------------ |
| `try/except/finally` | Handle exceptions        |
| `raise exception`    | Raise exception          |
| `assert condition`   | Assert condition is true |

## Object-Oriented Programming

| Function/Method       | Definition               |
| --------------------- | ------------------------ |
| `class ClassName:`    | Define class             |
| `def __init__(self):` | Constructor method       |
| `def __str__(self):`  | String representation    |
| `def __repr__(self):` | Developer representation |
| `super()`             | Access parent class      |
| `property`            | Create property          |
| `staticmethod`        | Create static method     |
| `classmethod`         | Create class method      |

## Import and Modules

| Statement                 | Definition                         |
| ------------------------- | ---------------------------------- |
| `import module`           | Import module                      |
| `from module import name` | Import specific name               |
| `import module as alias`  | Import with alias                  |
| `from module import *`    | Import all names (not recommended) |
| `__name__`                | Module name variable               |
| `__file__`                | Module file path                   |

## Standard Library - os Module

| Function                 | Definition                     |
| ------------------------ | ------------------------------ |
| `os.getcwd()`            | Get current working directory  |
| `os.chdir(path)`         | Change current directory       |
| `os.listdir(path)`       | List directory contents        |
| `os.mkdir(path)`         | Create directory               |
| `os.makedirs(path)`      | Create directories recursively |
| `os.remove(path)`        | Remove file                    |
| `os.rmdir(path)`         | Remove directory               |
| `os.path.exists(path)`   | Check if path exists           |
| `os.path.isfile(path)`   | Check if path is file          |
| `os.path.isdir(path)`    | Check if path is directory     |
| `os.path.join(*paths)`   | Join path components           |
| `os.path.basename(path)` | Get filename from path         |
| `os.path.dirname(path)`  | Get directory from path        |

## Standard Library - sys Module

| Function/Variable | Definition             |
| ----------------- | ---------------------- |
| `sys.argv`        | Command line arguments |
| `sys.exit(code)`  | Exit program           |
| `sys.path`        | Module search path     |
| `sys.version`     | Python version         |
| `sys.platform`    | Platform identifier    |

## Standard Library - datetime Module

| Class/Function                 | Definition                |
| ------------------------------ | ------------------------- |
| `datetime.datetime.now()`      | Current date and time     |
| `datetime.date.today()`        | Current date              |
| `datetime.datetime.strptime()` | Parse string to datetime  |
| `datetime.datetime.strftime()` | Format datetime to string |
| `datetime.timedelta()`         | Time difference           |

## Standard Library - random Module

| Function                       | Definition                        |
| ------------------------------ | --------------------------------- |
| `random.random()`              | Random float between 0 and 1      |
| `random.randint(a, b)`         | Random integer between a and b    |
| `random.choice(sequence)`      | Random element from sequence      |
| `random.shuffle(list)`         | Shuffle list in place             |
| `random.sample(population, k)` | Random sample without replacement |
| `random.seed(x)`               | Initialize random generator       |

## Standard Library - math Module

| Function         | Definition          |
| ---------------- | ------------------- |
| `math.sqrt(x)`   | Square root         |
| `math.pow(x, y)` | x to the power of y |
| `math.ceil(x)`   | Ceiling (round up)  |
| `math.floor(x)`  | Floor (round down)  |
| `math.sin(x)`    | Sine                |
| `math.cos(x)`    | Cosine              |
| `math.tan(x)`    | Tangent             |
| `math.log(x)`    | Natural logarithm   |
| `math.log10(x)`  | Base-10 logarithm   |
| `math.pi`        | Pi constant         |
| `math.e`         | Euler's number      |

## Standard Library - json Module

| Function               | Definition             |
| ---------------------- | ---------------------- |
| `json.loads(string)`   | Parse JSON string      |
| `json.dumps(obj)`      | Convert to JSON string |
| `json.load(file)`      | Load JSON from file    |
| `json.dump(obj, file)` | Write JSON to file     |

## Standard Library - re Module

| Function                        | Definition             |
| ------------------------------- | ---------------------- |
| `re.search(pattern, string)`    | Search for pattern     |
| `re.match(pattern, string)`     | Match pattern at start |
| `re.findall(pattern, string)`   | Find all matches       |
| `re.sub(pattern, repl, string)` | Replace matches        |
| `re.split(pattern, string)`     | Split by pattern       |
| `re.compile(pattern)`           | Compile regex pattern  |

## Control Flow

| Statement               | Definition                   |
| ----------------------- | ---------------------------- |
| `if condition:`         | Conditional execution        |
| `elif condition:`       | Else if condition            |
| `else:`                 | Default condition            |
| `for item in iterable:` | Iterate over sequence        |
| `while condition:`      | Loop while condition is true |
| `break`                 | Exit loop                    |
| `continue`              | Skip to next iteration       |
| `pass`                  | Do nothing (placeholder)     |

## Comprehensions

| Syntax                        | Definition           |
| ----------------------------- | -------------------- |
| `[expr for item in iterable]` | List comprehension   |
| `{expr for item in iterable}` | Set comprehension    |
| `{k: v for item in iterable}` | Dict comprehension   |
| `(expr for item in iterable)` | Generator expression |

---

## Usage Examples

```python
# Basic operations
name = input("Enter name: ")
age = int(input("Enter age: "))
print(f"Hello {name}, you are {age} years old")

# List operations
numbers = [1, 2, 3, 4, 5]
numbers.append(6)
total = sum(numbers)
maximum = max(numbers)

# String operations
text = "  Hello World  "
clean_text = text.strip().lower()
words = clean_text.split()

# Dictionary operations
person = {"name": "Alice", "age": 30}
name = person.get("name", "Unknown")
person.update({"city": "New York"})

# File operations
with open("data.txt", "w") as file:
    file.write("Hello, World!")

with open("data.txt", "r") as file:
    content = file.read()

# List comprehension
squares = [x**2 for x in range(10)]
evens = [x for x in range(20) if x % 2 == 0]

# Exception handling
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero")
finally:
    print("Cleanup code here")

# Class definition
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        return f"Hello, I'm {self.name}"

# Using modules
import datetime
import random

today = datetime.date.today()
random_number = random.randint(1, 100)
```

---

_This reference covers the most frequently used Python methods and functions. For complete documentation, visit [docs.python.org](https://docs.python.org/)._
