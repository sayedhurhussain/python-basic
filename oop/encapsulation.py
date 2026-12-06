# Encapsulation in Python

class Student:
    def __init__(self, name, marks):
        self.__name = name  # Private attribute
        self.__marks = marks  # Private attribute

    def get_name(self):
        return self.__name

    def set_name(self, name):
        self.__name = name

    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):
        self.__marks = marks

print("Creating Student object...")
s1 = Student("Alice", 85)
print("Student Name:", s1.get_name())
print("Student Marks:", s1.get_marks())