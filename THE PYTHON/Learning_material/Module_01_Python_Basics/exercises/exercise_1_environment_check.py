# Exercise 1: Environment Check
# Create a program that displays information about your Python environment

import sys
import datetime

print("=== Python Environment Check ===")
print()

# Display Python version
print("Python Version Information:")
print("Python Version:", sys.version)
print("Python Version Info:", sys.version_info)
print()

# Display current date and time
current_time = datetime.datetime.now()
print("Current Date and Time:", current_time.strftime("%Y-%m-%d %H:%M:%S"))
print()

# Welcome message
print("Welcome to Python Programming!")
print("Your environment is set up and ready to go!")
print()

# Additional system information
print("Platform:", sys.platform)
print("Python Executable:", sys.executable)

print("\n" + "="*50)
print("🐍 Happy Python Programming! 🐍")
print("="*50)
