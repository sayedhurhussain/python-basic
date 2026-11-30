a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

op = input("Enter operation (+, -, *, /): ")

if op == "+":
    result = a + b
    print(f"Result: {result}")
elif op == "-":
    result = a - b
    print(f"Result: {result}")
elif op == "*":
    result = a * b
    print(f"Result: {result}")
elif op == "/":
    if b != 0:
        result = a / b
        print(f"Result: {result}")
    else:
        print("Error: Division by zero is not allowed.")
else:
    print("Error: Invalid operation. Please use +, -, *, or /.")