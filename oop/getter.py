# Getter Method
# only the getter (no setter), the attribute becomes read-only. 
class Circle:
    def __init__(self, radius):
        self._radius = radius

    @property
    def area(self):
        return 3.14159 * self._radius ** 2


c = Circle(5)
print(c.area)     # 78.53975
# c.area = 100    # AttributeError: can't set attribute