# 10. Higher-Order Functions
# 
# Functions that take or return other functions.

def apply(func, x):
    return func(x)

print(apply(lambda n: n ** 2, 5))   # 25