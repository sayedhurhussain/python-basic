class Person:
    name = "John Doe"

    # def changeName(self, name):
    #     # self.name = name
    #     # Person.name = name  # Change the class variable
    #     self.__class__.name = name  # Change the class variable using self.__class__

    @classmethod
    def changeName(cls, name):
        cls.name = name  # Change the class variable using cls
        
p1 = Person()
print(p1.name)  # Output: John Doe
p1.changeName("Alice")
print(p1.name)  # Output: Alice
print(Person.name)  # Output: John Doe