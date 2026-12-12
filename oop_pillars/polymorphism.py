# Polymorphism
# Polymorphism means different objects can respond to the same method or operation in different ways.

class EmailNotification:

    def send(self):
        print("Sending email")


class SMSNotification:

    def send(self):
        print("Sending SMS")


def notify(notification):
    notification.send()


notify(EmailNotification())
notify(SMSNotification())