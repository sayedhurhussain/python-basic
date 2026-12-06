# Abstraction in Python

class car:

    def __init__(self):
        self.acc = False
        self.brake = False
        self.clutch = False

    def start(self):
        self.acc = True
        self.brake = True
        print("Car is starting...")

car1 = car()
car1.start()