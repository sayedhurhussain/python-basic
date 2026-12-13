# 10. Creating Custom Exceptions
# Python allows you to create your own exception classes.

# Custom exceptions are useful when developing larger applications.

class InsufficientBalanceError(Exception):
    pass


def withdraw(balance, amount):

    if amount > balance:
        raise InsufficientBalanceError(
            "Insufficient account balance."
        )

    return balance - amount


try:
    remaining = withdraw(10000, 15000)
    print("Remaining balance:", remaining)

except InsufficientBalanceError as error:
    print(error)