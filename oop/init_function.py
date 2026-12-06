# Constructor function is a special function that is automatically called when an object of a class is created. It is used to initialize the attributes of the class. In Python, the constructor function is defined using the __init__() method.
# __init__function is a special method in Python classes that is automatically called when an object of the class is created. It is used to initialize the attributes of the class. The __init__() method takes at least one argument, self, which refers to the instance of the class being created.

class Student:

    # Default constructor
    def __init__(self):
        pass

    # Parameterized constructor
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
        print("Constructor function is called.")

s1 = Student("Alice", 85)
print(s1.name)
print(s1.marks)

s2 = Student("Bob", 90)
print(s2.name)
print(s2.marks)

