# *args — tuple of positional arguments:
def total(*args):
    return sum(args)

print(total(1, 2, 3, 4))   # 10


# **kwargs — dictionary of keyword arguments:
def profile(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

profile(name="Alice", age=25, city="NYC")
# name: Alice
# age: 25
# city: NYC