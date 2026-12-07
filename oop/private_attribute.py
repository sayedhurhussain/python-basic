# Private Attributes

class Account:
    def __init__(self, acc_no, acc_pass):
        self.acc_no = acc_no  # Public attribute
        self.__acc_pass = acc_pass  # Private attribute

    def reset_pass(self):
        print(self.__acc_pass)  # Accessing private attribute within the class


acc1 = Account("123456", "password123")
# Accessing public attribute
print(acc1.acc_no)  # Output: 123456

print(acc1.reset_pass())  # Output: password123

# Accessing private attribute (will raise an AttributeError)
print(acc1.__acc_pass)  # This will raise an error because __acc_pass is a private attribute