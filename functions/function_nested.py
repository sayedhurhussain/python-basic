# 8. Nested Functions & Closures

# inner remembers msg even after outer finishes — this is a closure.
def outer(msg):
    def inner():
        print(msg)
    return inner

greeting = outer("Hello")
greeting()          # Hello