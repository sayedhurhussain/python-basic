# Super Method
class Car:

    def __init__(self, type):
        self.type = type

    @staticmethod
    def start():
        print("Car is starting")

    @staticmethod
    def stop():
        print("Car is stopping")

class ElectricCar(Car):
    def __init__(self, name, type):
        super().__init__(type)
        self.name = name
        super().start()  # Call the start method from the parent class

car1 = ElectricCar("Tesla", "Red")
print(car1.name)  # Output: Tesla
print(car1.type)  # Output: Red