# Encapsulation
# Encapsulation means keeping data and the methods that operate on that data together,
# while controlling how the internal data is accessed or modified.

class BankAccount:

    def __init__(self, balance):
        self._balance = balance

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount

    def get_balance(self):
        return self._balance


account = BankAccount(5000)

account.deposit(2000)

print(account.get_balance())