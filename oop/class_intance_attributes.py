# Class Instance Attributes

class Student:
    college_name = "ABC College"  # Class attribute
    name = "John"  # Instance attribute

    # Parameterized constructor
    def __init__(self, name, marks):
        self.name = name # Object attribute
        self.marks = marks
        print("Constructor function is called.")

s1 = Student("Alice", 85)
print(s1.name)
print(s1.marks)

s2 = Student("Bob", 90)
print(s2.name)
print(s2.marks)
print(s2.college_name)

