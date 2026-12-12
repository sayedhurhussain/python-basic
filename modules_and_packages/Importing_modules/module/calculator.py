# What is a Module?
# A module is simply a Python file (.py) that contains reusable code, such as:
# - Variables
# - Functions
# - Classes
# - Statements
# Instead of writing everything in one Python file, you can separate your code into multiple files and import them when needed.

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"

    return a / b