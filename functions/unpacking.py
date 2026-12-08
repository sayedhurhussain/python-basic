# 14. * and ** Unpacking at Call Site

def add(a, b, c):
    return a + b + c

nums = [1, 2, 3]
print(add(*nums))          # 6

data = {"a": 1, "b": 2, "c": 3}
print(add(**data))         # 6