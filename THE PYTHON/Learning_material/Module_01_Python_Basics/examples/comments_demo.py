# Comments and Documentation Examples

# This is a single-line comment
# Comments help explain what your code does

print("This line will run")  # This is an inline comment

# Multi-line comments using triple quotes
"""
This is a multi-line comment.
It can span multiple lines and is useful for:
- Explaining complex logic
- Adding documentation
- Temporarily disabling code blocks
"""

'''
You can also use single quotes
for multi-line comments.
Both work the same way!
'''

# Commenting best practices:
# 1. Explain WHY, not just WHAT
# 2. Keep comments updated with code changes
# 3. Use clear, concise language

# Good comment - explains the purpose
base_price = 100
tax = 15
total_price = base_price + tax  # Calculate final price including tax

# Poor comment - just repeats the code
x = 5
x = x + 1  # Add 1 to x

# Docstrings (we'll learn more about these later)
def greet():
    """
    This function prints a greeting message.
    Docstrings describe what functions do.
    """
    print("Hello from the function!")

# Temporary code disabling
print("This will run")
# print("This won't run because it's commented out")

"""
print("This entire block is commented out")
print("None of these lines will execute")
print("Useful for testing!")
"""

print("Comments make code readable and maintainable!")
