# Inheritance

class Car:
    color = "Red"
    @staticmethod
    def start():
        print("Car is starting")

    @staticmethod
    def stop():
        print("Car is stopping")

class ElectricCar(Car):
    def __init__(self, name):
        self.name = name

car1 = ElectricCar("Tesla")
print(car1.name)  # Output: Tesla
print(car1.color)  # Output: Red
car1.start()  # Output: Car is starting

print("-----")

car2 = ElectricCar("Nissan Leaf")
print(car2.name)  # Output: Nissan Leaf
print(car2.color)  # Output: Red

