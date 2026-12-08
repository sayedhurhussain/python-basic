# c) Default Arguments

def greet(name, greeting="Hello"):
    print(f"{greeting}, {name}!")

greet("Alice")              # Hello, Alice!
greet("Bob", "Hi")          # Hi, Bob!

# Rule: 
# def f(a, b=10):     # ✅ valid
#     pass

# def f(a=10, b):     # ❌ SyntaxError
#     pass