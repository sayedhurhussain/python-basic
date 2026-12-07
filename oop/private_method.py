# Private Methods

class Person:
    __name = "John"  # Private attribute

    def __hello(self):  # Private method
        print("Hello, Person!")

    def welcome(self):
        self.__hello()  # Accessing private method within the class

p1 = Person()

print(p1.welcome())  # Output: Hello, Person!
# Accessing private method (will raise an AttributeError)
p1.__hello()  # This will raise an error because __hello is a private method