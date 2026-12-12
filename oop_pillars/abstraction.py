# Abstraction
# Abstraction means exposing essential functionality while hiding implementation details.

# Python provides abstract classes through the abc module.

from abc import ABC, abstractmethod


class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


class CardPayment(Payment):

    def pay(self, amount):
        print(f"Paid {amount} using card")


payment = CardPayment()

payment.pay(5000)