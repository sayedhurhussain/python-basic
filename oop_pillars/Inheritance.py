# Inheritance
# Inheritance allows one class to reuse attributes and methods from another class.
# - Parent class: Base class.
# - Child class: Derived class.

class User:

    def __init__(self, name):
        self.name = name

    def login(self):
        print(f"{self.name} logged in")


class Admin(User):

    def delete_user(self):
        print("User deleted")


admin = Admin("Sayed")

admin.login()
admin.delete_user()