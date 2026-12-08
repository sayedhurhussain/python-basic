def full(a, b=2, *args, **kwargs):
    print(a, b, args, kwargs)

full(1, 3, 4, 5, x=10, y=20)
# 1 3 (4, 5) {'x': 10, 'y': 20}