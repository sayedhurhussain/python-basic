# Using super()
# super() allows a child class to call methods from its parent class.

class User:

    def __init__(self, name):
        self.name = name


class Admin(User):

    def __init__(self, name, role):
        super().__init__(name)
        self.role = role


admin = Admin("Sayed", "Administrator")

print(admin.name)
print(admin.role)