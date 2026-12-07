class student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

s1 = student("Alice", 20)
print(s1.name) 
del s1
print(s1.name)  # This will raise an error because s1 has been deleted