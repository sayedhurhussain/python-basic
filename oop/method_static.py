# Static Methods in Python
class Student:
    college_name = "ABC College"  # Class attribute

    # Parameterized constructor
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    
    # Method
    def welcome(self):
        print("Welcome,", self.name, "student of", self.college_name)

    # Static method
    @staticmethod # Decorator to define a static method
    def hello():
        print("Hello, welcome to", Student.college_name)
        
    def marks(self):
        return self.marks

s1 = Student("Alice", 85)
s1.welcome()
s1.hello()
print("Marks:", s1.marks)

