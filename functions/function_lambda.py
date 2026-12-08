# 6. Lambda Functions (Anonymous Functions)

# A lambda is a small, one-line function without a name.

square = lambda x: x * x
print(square(5))    # 25

# With map, filter, sorted
nums = [1, 2, 3, 4]

# map
print(list(map(lambda x: x * 2, nums)))       # [2, 4, 6, 8]

# filter
print(list(filter(lambda x: x % 2 == 0, nums)))  # [2, 4]

# sorted
words = ["apple", "pie", "banana"]
print(sorted(words, key=lambda w: len(w)))    # ['pie', 'apple', 'banana']