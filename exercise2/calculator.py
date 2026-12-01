# Exercise 2: Calculator
# Take two numbers from the user.

# Perform:
# - Addition
# - Subtraction
# - Multiplication
# - Division
# Hint: Convert input using float().

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print(f"Addition: {num1 + num2}")
print(f"Subtraction: {num1 - num2}")
print(f"Multiplication: {num1 * num2}")

if num2 != 0:
    print(f"Division: {num1 / num2}")
else:
    print("Cannot divide by zero.")