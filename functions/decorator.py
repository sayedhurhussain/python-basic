# 11. Decorators (Brief Intro)

# A decorator wraps a function to extend its behavior.

def logger(func):
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

@logger
def add(a, b):
    return a + b

print(add(2, 3))
# Calling add
# 5