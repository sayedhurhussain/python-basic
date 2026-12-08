# onlocal scope (also called the enclosing scope) refers to the namespace of an outer function that surrounds a nested inner function
def outer():
    x = 10
    def inner():
        nonlocal x
        x += 5
    inner()
    print(x)       # 15

outer()