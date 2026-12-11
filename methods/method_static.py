# C. Static Method
# Uses @staticmethod.

# It doesn't automatically receive self or cls.

class Calculator:

    @staticmethod
    def add(a, b):
        return a + b


print(Calculator.add(10, 20))