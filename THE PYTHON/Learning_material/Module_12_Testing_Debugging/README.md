# Module 12: Testing, Debugging & Best Practices

## 🎯 Learning Objectives

By the end of this module, you will:

-   Write comprehensive unit tests with unittest and pytest
-   Implement test-driven development (TDD)
-   Master debugging techniques and tools
-   Apply code quality practices and linting
-   Use profiling tools for performance optimization
-   Follow Python best practices and PEP guidelines

## 📖 Theory

### Testing Fundamentals

Testing is the process of evaluating software to ensure it behaves as expected. Good tests provide confidence in code reliability and facilitate safe refactoring.

#### Types of Testing:

1. **Unit Tests**: Test individual functions or methods
2. **Integration Tests**: Test interaction between components
3. **End-to-End Tests**: Test complete user workflows
4. **Performance Tests**: Test system performance under load

### Test-Driven Development (TDD)

TDD follows the Red-Green-Refactor cycle:
1. **Red**: Write a failing test first
2. **Green**: Write minimal code to pass the test
3. **Refactor**: Improve code while keeping tests green

```python
# Example TDD cycle for a calculator class

# Step 1: Red - Write failing test
def test_calculator_add():
    calc = Calculator()
    result = calc.add(2, 3)
    assert result == 5

# Step 2: Green - Minimal implementation
class Calculator:
    def add(self, a, b):
        return a + b

# Step 3: Refactor - Improve if needed
class Calculator:
    """A simple calculator class."""
    
    def add(self, a: float, b: float) -> float:
        """Add two numbers and return the result."""
        return a + b
```

## Testing with unittest

Python's built-in testing framework based on xUnit pattern.

### Basic unittest Structure

```python
import unittest
from math import sqrt

class Calculator:
    def add(self, a, b):
        return a + b
    
    def subtract(self, a, b):
        return a - b
    
    def multiply(self, a, b):
        return a * b
    
    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    
    def square_root(self, x):
        if x < 0:
            raise ValueError("Cannot calculate square root of negative number")
        return sqrt(x)

class TestCalculator(unittest.TestCase):
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        self.calc = Calculator()
    
    def tearDown(self):
        """Clean up after each test method."""
        # Usually not needed for simple tests
        pass
    
    def test_add_positive_numbers(self):
        """Test adding positive numbers."""
        result = self.calc.add(2, 3)
        self.assertEqual(result, 5)
    
    def test_add_negative_numbers(self):
        """Test adding negative numbers."""
        result = self.calc.add(-1, -1)
        self.assertEqual(result, -2)
    
    def test_subtract(self):
        """Test subtraction."""
        result = self.calc.subtract(5, 3)
        self.assertEqual(result, 2)
    
    def test_multiply(self):
        """Test multiplication."""
        result = self.calc.multiply(3, 4)
        self.assertEqual(result, 12)
    
    def test_divide(self):
        """Test division."""
        result = self.calc.divide(10, 2)
        self.assertEqual(result, 5.0)
    
    def test_divide_by_zero(self):
        """Test division by zero raises exception."""
        with self.assertRaises(ValueError):
            self.calc.divide(10, 0)
    
    def test_square_root(self):
        """Test square root calculation."""
        result = self.calc.square_root(9)
        self.assertAlmostEqual(result, 3.0, places=7)
    
    def test_square_root_negative(self):
        """Test square root of negative number raises exception."""
        with self.assertRaises(ValueError):
            self.calc.square_root(-1)

if __name__ == '__main__':
    unittest.main()
```

### Advanced unittest Features

```python
import unittest
from unittest.mock import Mock, patch, MagicMock
import requests

class WeatherService:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://api.weather.com"
    
    def get_temperature(self, city):
        """Get current temperature for a city."""
        url = f"{self.base_url}/weather"
        params = {"city": city, "key": self.api_key}
        
        response = requests.get(url, params=params)
        if response.status_code == 200:
            data = response.json()
            return data.get("temperature")
        else:
            raise ValueError(f"Failed to get weather data: {response.status_code}")
    
    def is_hot(self, city, threshold=80):
        """Check if temperature is above threshold."""
        temp = self.get_temperature(city)
        return temp > threshold

class TestWeatherService(unittest.TestCase):
    
    def setUp(self):
        self.service = WeatherService("test-api-key")
    
    @patch('requests.get')
    def test_get_temperature_success(self, mock_get):
        """Test successful temperature retrieval."""
        # Mock the response
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"temperature": 75}
        mock_get.return_value = mock_response
        
        result = self.service.get_temperature("New York")
        
        self.assertEqual(result, 75)
        mock_get.assert_called_once_with(
            "https://api.weather.com/weather",
            params={"city": "New York", "key": "test-api-key"}
        )
    
    @patch('requests.get')
    def test_get_temperature_api_error(self, mock_get):
        """Test API error handling."""
        mock_response = Mock()
        mock_response.status_code = 404
        mock_get.return_value = mock_response
        
        with self.assertRaises(ValueError):
            self.service.get_temperature("Unknown City")
    
    @patch.object(WeatherService, 'get_temperature')
    def test_is_hot_true(self, mock_get_temp):
        """Test is_hot returns True for high temperature."""
        mock_get_temp.return_value = 85
        
        result = self.service.is_hot("Phoenix")
        
        self.assertTrue(result)
        mock_get_temp.assert_called_once_with("Phoenix")
    
    @patch.object(WeatherService, 'get_temperature')
    def test_is_hot_false(self, mock_get_temp):
        """Test is_hot returns False for low temperature."""
        mock_get_temp.return_value = 70
        
        result = self.service.is_hot("Seattle")
        
        self.assertFalse(result)

    def test_multiple_assertions(self):
        """Example of multiple assertion methods."""
        data = [1, 2, 3, 4, 5]
        
        self.assertIn(3, data)
        self.assertNotIn(10, data)
        self.assertGreater(len(data), 3)
        self.assertLess(len(data), 10)
        self.assertIsInstance(data, list)
        self.assertIsNotNone(data)

if __name__ == '__main__':
    unittest.main(verbosity=2)
```

## Testing with pytest

pytest is a more modern and flexible testing framework with powerful features.

### Basic pytest Usage

```python
# test_calculator_pytest.py
import pytest
from math import sqrt

class Calculator:
    def add(self, a, b):
        return a + b
    
    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b

# Pytest fixtures
@pytest.fixture
def calculator():
    """Create a calculator instance for testing."""
    return Calculator()

@pytest.fixture
def sample_data():
    """Sample data for testing."""
    return {
        "numbers": [1, 2, 3, 4, 5],
        "expected_sum": 15,
        "expected_avg": 3.0
    }

# Test functions (no class required)
def test_add_positive(calculator):
    """Test adding positive numbers."""
    assert calculator.add(2, 3) == 5

def test_add_negative(calculator):
    """Test adding negative numbers."""
    assert calculator.add(-1, -1) == -2

def test_divide_by_zero(calculator):
    """Test division by zero raises exception."""
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        calculator.divide(10, 0)

# Parameterized tests
@pytest.mark.parametrize("a, b, expected", [
    (2, 3, 5),
    (0, 0, 0),
    (-1, 1, 0),
    (10, -5, 5),
])
def test_add_parametrized(calculator, a, b, expected):
    """Test addition with multiple parameter sets."""
    assert calculator.add(a, b) == expected

@pytest.mark.parametrize("a, b, expected", [
    (10, 2, 5),
    (9, 3, 3),
    (7, 1, 7),
    (0, 5, 0),
])
def test_divide_parametrized(calculator, a, b, expected):
    """Test division with multiple parameter sets."""
    assert calculator.divide(a, b) == expected

# Test marks for organization
@pytest.mark.slow
def test_slow_operation():
    """Test marked as slow."""
    import time
    time.sleep(0.1)  # Simulate slow operation
    assert True

@pytest.mark.integration
def test_integration_example():
    """Test marked as integration test."""
    # Integration test logic here
    assert True

# Using fixtures with data
def test_sample_data_usage(sample_data):
    """Test using sample data fixture."""
    numbers = sample_data["numbers"]
    assert sum(numbers) == sample_data["expected_sum"]
    assert sum(numbers) / len(numbers) == sample_data["expected_avg"]
```

### Advanced pytest Features

```python
# conftest.py - Shared fixtures
import pytest
import tempfile
import os
from unittest.mock import Mock

@pytest.fixture(scope="session")
def database_connection():
    """Session-scoped fixture for database connection."""
    # Setup: Create connection
    connection = Mock()  # In real code, create actual DB connection
    yield connection
    # Teardown: Close connection
    connection.close()

@pytest.fixture
def temp_file():
    """Create a temporary file for testing."""
    with tempfile.NamedTemporaryFile(mode='w+', delete=False) as f:
        f.write("test content")
        temp_path = f.name
    
    yield temp_path
    
    # Cleanup
    os.unlink(temp_path)

# test_advanced_pytest.py
import pytest
import json
from unittest.mock import patch, Mock

class DataProcessor:
    def __init__(self, database):
        self.database = database
    
    def process_user_data(self, user_id):
        """Process user data from database."""
        user = self.database.get_user(user_id)
        if not user:
            return None
        
        return {
            "id": user["id"],
            "name": user["name"].upper(),
            "email": user["email"].lower(),
            "age_group": "adult" if user["age"] >= 18 else "minor"
        }
    
    def save_to_file(self, data, filename):
        """Save data to JSON file."""
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)

@pytest.fixture
def mock_database():
    """Mock database for testing."""
    db = Mock()
    db.get_user.return_value = {
        "id": 1,
        "name": "John Doe",
        "email": "JOHN@EXAMPLE.COM",
        "age": 25
    }
    return db

@pytest.fixture
def data_processor(mock_database):
    """Create DataProcessor with mock database."""
    return DataProcessor(mock_database)

def test_process_user_data_success(data_processor, mock_database):
    """Test successful user data processing."""
    result = data_processor.process_user_data(1)
    
    assert result == {
        "id": 1,
        "name": "JOHN DOE",
        "email": "john@example.com", 
        "age_group": "adult"
    }
    
    mock_database.get_user.assert_called_once_with(1)

def test_process_user_data_not_found(data_processor, mock_database):
    """Test handling of non-existent user."""
    mock_database.get_user.return_value = None
    
    result = data_processor.process_user_data(999)
    
    assert result is None

def test_save_to_file(data_processor, temp_file):
    """Test saving data to file."""
    test_data = {"name": "Test", "value": 123}
    
    data_processor.save_to_file(test_data, temp_file)
    
    # Verify file contents
    with open(temp_file, 'r') as f:
        saved_data = json.load(f)
    
    assert saved_data == test_data

# Property-based testing with hypothesis
try:
    from hypothesis import given, strategies as st
    
    @given(st.integers(), st.integers())
    def test_add_commutative(calculator, a, b):
        """Test that addition is commutative."""
        assert calculator.add(a, b) == calculator.add(b, a)
    
    @given(st.lists(st.integers(), min_size=1))
    def test_sum_positive(numbers):
        """Test sum with generated lists."""
        result = sum(numbers)
        assert isinstance(result, int)
        
except ImportError:
    pass  # hypothesis not installed

# Custom markers and configuration
pytestmark = pytest.mark.unit  # Mark all tests in this module

class TestEdgeCases:
    """Test class for edge cases."""
    
    @pytest.mark.xfail(reason="Known bug in division")
    def test_division_precision(self, calculator):
        """Test that should fail due to floating point precision."""
        result = calculator.divide(1, 3)
        assert result == 0.3333333333333333  # This might fail due to precision
    
    @pytest.mark.skip(reason="Feature not implemented yet")
    def test_future_feature(self):
        """Test for future feature."""
        assert False  # This test is skipped
```

## Debugging Techniques

### Using the Python Debugger (pdb)

```python
import pdb

def complex_calculation(data):
    """Example function with debugging."""
    result = []
    
    for i, item in enumerate(data):
        # Set breakpoint
        pdb.set_trace()
        
        if item > 0:
            processed = item ** 2
        else:
            processed = abs(item)
        
        result.append(processed)
    
    return result

# Usage: python -m pdb script.py
# Common pdb commands:
# n (next line)
# s (step into)
# c (continue)
# l (list source)
# p variable_name (print variable)
# pp variable_name (pretty print)
# h (help)
# q (quit)

# Example with conditional breakpoint
def debug_example():
    numbers = [1, -2, 3, -4, 5]
    
    for i, num in enumerate(numbers):
        if i == 3:  # Set condition for breakpoint
            pdb.set_trace()
        
        processed = num * 2
        print(f"Processed {num} -> {processed}")

# Using breakpoint() (Python 3.7+)
def modern_debugging():
    data = [1, 2, 3, 4, 5]
    
    for item in data:
        breakpoint()  # Modern way to set breakpoint
        result = item ** 2
        print(result)
```

### Logging for Debugging

```python
import logging
import sys
from datetime import datetime

# Configure logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('app.log'),
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger(__name__)

class DataAnalyzer:
    def __init__(self):
        self.logger = logging.getLogger(self.__class__.__name__)
    
    def analyze_data(self, data):
        """Analyze data with comprehensive logging."""
        self.logger.info(f"Starting data analysis with {len(data)} items")
        
        try:
            # Data validation
            if not data:
                self.logger.warning("Empty data provided")
                return None
            
            self.logger.debug(f"Data types: {[type(item).__name__ for item in data[:5]]}")
            
            # Process data
            numeric_data = []
            for i, item in enumerate(data):
                try:
                    num = float(item)
                    numeric_data.append(num)
                    self.logger.debug(f"Converted item {i}: {item} -> {num}")
                except ValueError as e:
                    self.logger.warning(f"Could not convert item {i} ({item}): {e}")
                    continue
            
            if not numeric_data:
                self.logger.error("No valid numeric data found")
                raise ValueError("No valid data to analyze")
            
            # Calculate statistics
            mean = sum(numeric_data) / len(numeric_data)
            maximum = max(numeric_data)
            minimum = min(numeric_data)
            
            results = {
                "count": len(numeric_data),
                "mean": mean,
                "max": maximum,
                "min": minimum
            }
            
            self.logger.info(f"Analysis complete: {results}")
            return results
            
        except Exception as e:
            self.logger.error(f"Analysis failed: {e}", exc_info=True)
            raise

# Usage example
analyzer = DataAnalyzer()
test_data = [1, 2, "3", 4.5, "invalid", 6]
result = analyzer.analyze_data(test_data)
```

### Performance Profiling

```python
import cProfile
import time
from functools import wraps

# Simple timing decorator
def timer(func):
    """Decorator to time function execution."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"{func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper

# Context manager for timing
class Timer:
    def __init__(self, description="Operation"):
        self.description = description
    
    def __enter__(self):
        self.start = time.perf_counter()
        return self
    
    def __exit__(self, *args):
        end = time.perf_counter()
        print(f"{self.description} took {end - self.start:.4f} seconds")

# Example functions to profile
@timer
def slow_function():
    """Simulate slow operation."""
    time.sleep(0.1)
    return sum(i**2 for i in range(10000))

@timer
def fast_function():
    """Simulate fast operation."""
    return sum(range(1000))

# Memory profiling example
def memory_intensive_function():
    """Function that uses memory inefficiently."""
    # Bad: Create large list in memory
    data = list(range(1000000))
    result = sum(data)
    
    # Better: Use generator
    # result = sum(range(1000000))
    
    return result

# Profile with cProfile
def run_profile():
    """Run profiling example."""
    cProfile.run('slow_function()', 'profile_stats')
    
    # Analyze profile results
    import pstats
    stats = pstats.Stats('profile_stats')
    stats.sort_stats('cumulative')
    stats.print_stats(10)  # Top 10 functions

# Line profiler example (requires line_profiler package)
# @profile  # Uncomment when using kernprof
def line_by_line_example():
    """Example for line-by-line profiling."""
    data = []
    for i in range(1000):
        data.append(i ** 2)
    
    filtered = [x for x in data if x % 2 == 0]
    return sum(filtered)

# Memory profiler example (requires memory_profiler package)
# @profile  # Uncomment when using memory profiler
def memory_profile_example():
    """Example for memory profiling."""
    a = [1] * (10 ** 6)
    b = [2] * (2 * 10 ** 7)
    del b
    return a

if __name__ == "__main__":
    # Run timing examples
    slow_function()
    fast_function()
    
    # Context manager timing
    with Timer("Memory intensive operation"):
        result = memory_intensive_function()
    
    # Run profiler
    run_profile()
```

## Code Quality and Best Practices

### PEP 8 Style Guide

```python
# Good: Follow PEP 8 conventions
class UserAccountManager:
    """Manages user accounts with proper naming and structure."""
    
    def __init__(self, database_connection):
        self.db_connection = database_connection
        self.max_login_attempts = 3
    
    def create_user_account(self, username, email, password):
        """Create a new user account.
        
        Args:
            username (str): Unique username
            email (str): User's email address  
            password (str): User's password
            
        Returns:
            dict: Created user account data
            
        Raises:
            ValueError: If username already exists
        """
        if self._username_exists(username):
            raise ValueError(f"Username '{username}' already exists")
        
        # Hash password before storing
        hashed_password = self._hash_password(password)
        
        user_data = {
            'username': username,
            'email': email.lower(),
            'password_hash': hashed_password,
            'created_at': datetime.now(),
            'is_active': True
        }
        
        return self.db_connection.insert('users', user_data)
    
    def _username_exists(self, username):
        """Check if username already exists (private method)."""
        return self.db_connection.exists('users', {'username': username})
    
    def _hash_password(self, password):
        """Hash password securely (private method)."""
        import hashlib
        return hashlib.sha256(password.encode()).hexdigest()

# Bad: Poor naming and structure
class usrmgr:  # Bad class name
    def __init__(self, db):
        self.db = db
        self.MAX_ATTEMPTS = 3  # Should be lower_case
    
    def createUser(self, usr, em, pwd):  # Bad method and parameter names
        if self.db.get(usr):  # No proper check
            return False
        
        # No proper password hashing
        data = {'user': usr, 'email': em, 'pwd': pwd}
        return self.db.save(data)
```

### Type Hints

```python
from typing import List, Dict, Optional, Union, Callable, TypeVar, Generic
from dataclasses import dataclass
from enum import Enum

# Type aliases for clarity
UserId = int
UserData = Dict[str, Union[str, int, bool]]

class UserRole(Enum):
    ADMIN = "admin"
    USER = "user"
    GUEST = "guest"

@dataclass
class User:
    """User data class with type hints."""
    id: UserId
    username: str
    email: str
    role: UserRole
    is_active: bool = True
    metadata: Optional[Dict[str, str]] = None

# Generic types
T = TypeVar('T')

class Repository(Generic[T]):
    """Generic repository pattern."""
    
    def __init__(self) -> None:
        self._items: List[T] = []
    
    def add(self, item: T) -> None:
        """Add item to repository."""
        self._items.append(item)
    
    def get_by_id(self, item_id: int) -> Optional[T]:
        """Get item by ID."""
        for item in self._items:
            if hasattr(item, 'id') and item.id == item_id:
                return item
        return None
    
    def get_all(self) -> List[T]:
        """Get all items."""
        return self._items.copy()
    
    def filter(self, predicate: Callable[[T], bool]) -> List[T]:
        """Filter items by predicate function."""
        return [item for item in self._items if predicate(item)]

class UserService:
    """Service class with comprehensive type hints."""
    
    def __init__(self, user_repository: Repository[User]) -> None:
        self.repository = user_repository
    
    def create_user(
        self, 
        username: str, 
        email: str, 
        role: UserRole = UserRole.USER
    ) -> User:
        """Create a new user."""
        user_id = len(self.repository.get_all()) + 1
        user = User(
            id=user_id,
            username=username,
            email=email,
            role=role
        )
        self.repository.add(user)
        return user
    
    def get_active_users(self) -> List[User]:
        """Get all active users."""
        return self.repository.filter(lambda user: user.is_active)
    
    def search_users(self, query: str) -> List[User]:
        """Search users by username or email."""
        query_lower = query.lower()
        return self.repository.filter(
            lambda user: query_lower in user.username.lower() 
                        or query_lower in user.email.lower()
        )

# Usage with type checking
def example_usage() -> None:
    """Example of using typed classes."""
    user_repo: Repository[User] = Repository()
    user_service = UserService(user_repo)
    
    # Create users
    admin_user = user_service.create_user("admin", "admin@example.com", UserRole.ADMIN)
    regular_user = user_service.create_user("john", "john@example.com")
    
    # Type-safe operations
    active_users: List[User] = user_service.get_active_users()
    search_results: List[User] = user_service.search_users("john")
```

### Linting and Code Analysis

```python
# Example code that would be flagged by linters

# flake8 would flag these issues:
import os, sys  # Multiple imports on one line
unused_variable = "never used"  # Unused variable

def poorly_formatted_function( x,y ):  # Poor spacing
    if x>0:  # Missing spaces around operator
        return x*y  # Missing spaces
    else:
        return None

# mypy would flag these type issues:
def type_issues(data):  # Missing type hints
    return data + "string"  # Potential type error

# pylint would suggest improvements:
class badClass:  # Class name should be CamelCase
    def __init__(self):
        self.data = []
    
    def add_data(self, item):
        self.data.append(item)  # Could suggest using a more specific name

# Better version:
import os
import sys
from typing import List, Union

def well_formatted_function(x: float, y: float) -> Union[float, None]:
    """Multiply two numbers if x is positive.
    
    Args:
        x: First number
        y: Second number
        
    Returns:
        Product of x and y if x > 0, None otherwise
    """
    if x > 0:
        return x * y
    return None

def properly_typed_function(data: Union[str, int]) -> str:
    """Convert data to string with proper typing."""
    return str(data)

class WellNamedClass:
    """A properly formatted class."""
    
    def __init__(self) -> None:
        self._items: List[str] = []
    
    def add_item(self, item: str) -> None:
        """Add an item to the collection."""
        self._items.append(item)
    
    @property
    def items(self) -> List[str]:
        """Get all items."""
        return self._items.copy()
```

## 💻 Hands-On Examples

### Example 1: Testing a Web API Client

```python
import pytest
import requests
from unittest.mock import Mock, patch
from typing import Dict, Optional

class APIClient:
    """HTTP API client with proper error handling."""
    
    def __init__(self, base_url: str, api_key: str):
        self.base_url = base_url.rstrip('/')
        self.api_key = api_key
        self.session = requests.Session()
        self.session.headers.update({'Authorization': f'Bearer {api_key}'})
    
    def get_user(self, user_id: int) -> Optional[Dict]:
        """Get user by ID."""
        response = self.session.get(f'{self.base_url}/users/{user_id}')
        
        if response.status_code == 404:
            return None
        elif response.status_code == 200:
            return response.json()
        else:
            response.raise_for_status()
    
    def create_user(self, user_data: Dict) -> Dict:
        """Create a new user."""
        response = self.session.post(f'{self.base_url}/users', json=user_data)
        response.raise_for_status()
        return response.json()

# Test file
class TestAPIClient:
    """Test suite for APIClient."""
    
    @pytest.fixture
    def api_client(self):
        """Create API client for testing."""
        return APIClient("https://api.example.com", "test-key")
    
    @patch('requests.Session.get')
    def test_get_user_success(self, mock_get, api_client):
        """Test successful user retrieval."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'id': 1, 'name': 'John'}
        mock_get.return_value = mock_response
        
        result = api_client.get_user(1)
        
        assert result == {'id': 1, 'name': 'John'}
        mock_get.assert_called_once_with('https://api.example.com/users/1')
    
    @patch('requests.Session.get')
    def test_get_user_not_found(self, mock_get, api_client):
        """Test user not found scenario."""
        mock_response = Mock()
        mock_response.status_code = 404
        mock_get.return_value = mock_response
        
        result = api_client.get_user(999)
        
        assert result is None
    
    @patch('requests.Session.post')
    def test_create_user_success(self, mock_post, api_client):
        """Test successful user creation."""
        mock_response = Mock()
        mock_response.status_code = 201
        mock_response.json.return_value = {'id': 2, 'name': 'Jane'}
        mock_response.raise_for_status = Mock()
        mock_post.return_value = mock_response
        
        user_data = {'name': 'Jane', 'email': 'jane@example.com'}
        result = api_client.create_user(user_data)
        
        assert result == {'id': 2, 'name': 'Jane'}
        mock_post.assert_called_once_with(
            'https://api.example.com/users',
            json=user_data
        )
```

### Example 2: Performance Testing and Benchmarking

```python
import time
import pytest
from typing import List, Callable
from dataclasses import dataclass
from statistics import mean, stdev

@dataclass
class BenchmarkResult:
    """Results from a benchmark run."""
    name: str
    mean_time: float
    std_dev: float
    min_time: float
    max_time: float
    iterations: int

def benchmark(func: Callable, iterations: int = 100) -> BenchmarkResult:
    """Benchmark a function."""
    times = []
    
    for _ in range(iterations):
        start = time.perf_counter()
        func()
        end = time.perf_counter()
        times.append(end - start)
    
    return BenchmarkResult(
        name=func.__name__,
        mean_time=mean(times),
        std_dev=stdev(times) if len(times) > 1 else 0,
        min_time=min(times),
        max_time=max(times),
        iterations=iterations
    )

# Functions to benchmark
def list_comprehension_example():
    """List comprehension implementation."""
    return [x**2 for x in range(1000) if x % 2 == 0]

def generator_example():
    """Generator implementation."""
    return list(x**2 for x in range(1000) if x % 2 == 0)

def traditional_loop_example():
    """Traditional loop implementation."""
    result = []
    for x in range(1000):
        if x % 2 == 0:
            result.append(x**2)
    return result

# Performance tests
class TestPerformance:
    """Performance test suite."""
    
    def test_list_comprehension_performance(self):
        """Test list comprehension performance."""
        result = benchmark(list_comprehension_example, 1000)
        print(f"\nList comprehension: {result.mean_time:.6f}s ± {result.std_dev:.6f}s")
        
        # Performance assertion
        assert result.mean_time < 0.01  # Should complete in less than 10ms
    
    def test_generator_performance(self):
        """Test generator performance."""
        result = benchmark(generator_example, 1000)
        print(f"Generator: {result.mean_time:.6f}s ± {result.std_dev:.6f}s")
        
        assert result.mean_time < 0.01
    
    def test_traditional_loop_performance(self):
        """Test traditional loop performance."""
        result = benchmark(traditional_loop_example, 1000)
        print(f"Traditional loop: {result.mean_time:.6f}s ± {result.std_dev:.6f}s")
        
        assert result.mean_time < 0.01
    
    def test_performance_comparison(self):
        """Compare performance of different implementations."""
        implementations = [
            list_comprehension_example,
            generator_example,
            traditional_loop_example
        ]
        
        results = []
        for impl in implementations:
            result = benchmark(impl, 100)
            results.append(result)
        
        # Find fastest implementation
        fastest = min(results, key=lambda r: r.mean_time)
        print(f"\nFastest implementation: {fastest.name} ({fastest.mean_time:.6f}s)")
        
        # Ensure all implementations produce same result
        expected = list_comprehension_example()
        for impl in implementations:
            assert impl() == expected

# Memory usage testing
def test_memory_usage():
    """Test memory usage of different approaches."""
    import tracemalloc
    
    tracemalloc.start()
    
    # Test list vs generator memory usage
    data = list(range(100000))  # List approach
    snapshot1 = tracemalloc.take_snapshot()
    
    del data
    data_gen = (x for x in range(100000))  # Generator approach
    snapshot2 = tracemalloc.take_snapshot()
    
    stats = snapshot2.compare_to(snapshot1, 'lineno')
    
    print("\nMemory usage comparison:")
    for stat in stats[:3]:
        print(stat)

if __name__ == "__main__":
    # Run benchmarks
    test = TestPerformance()
    test.test_list_comprehension_performance()
    test.test_generator_performance() 
    test.test_traditional_loop_performance()
    test.test_performance_comparison()
    test_memory_usage()
```

## ��️ Practice Exercises

### Exercise 1: TDD Implementation
Implement a shopping cart class using TDD:
- Write tests first for add_item, remove_item, get_total
- Include edge cases (empty cart, invalid items, etc.)
- Add discount functionality

### Exercise 2: Mock Complex Dependencies
Create tests for a file processor that:
- Reads files from disk
- Makes HTTP requests
- Writes to database
- Use appropriate mocking strategies

### Exercise 3: Performance Testing
Build a performance testing suite for:
- Different sorting algorithms
- String manipulation methods
- Data structure operations

### Exercise 4: Debug Complex Issue
Debug a multi-threaded application with:
- Race conditions
- Memory leaks
- Performance bottlenecks

## 🎯 Mini Projects

### Project 1: Test Automation Framework
Build a comprehensive testing framework:
- Configurable test runners
- Custom assertions
- Report generation
- Parallel test execution

### Project 2: Code Quality Dashboard
Create a tool that:
- Runs multiple linters
- Generates quality reports
- Tracks metrics over time
- Integrates with CI/CD

### Project 3: Performance Monitor
Build a performance monitoring system:
- Real-time metrics collection
- Bottleneck detection
- Historical trend analysis
- Alerting system

## 🔍 Common Testing Pitfalls

1. **Testing Implementation Instead of Behavior**: Focus on what, not how
2. **Brittle Tests**: Tests that break with small changes
3. **Poor Test Names**: Names should describe the scenario
4. **Missing Edge Cases**: Always test boundary conditions
5. **Slow Tests**: Keep unit tests fast, use integration tests sparingly

## 📚 Additional Resources

- "Test-Driven Development with Python" by Harry Percival
- "Clean Code" by Robert C. Martin
- pytest documentation
- Python debugging guide
- PEP 8 Style Guide

---

_This module provides essential skills for writing reliable, maintainable Python code with comprehensive testing and debugging strategies._
