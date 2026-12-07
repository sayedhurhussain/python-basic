# Multi-Level Inheritance

class Car:
    @staticmethod
    def start():
        print("Car is starting")

    @staticmethod
    def stop():
        print("Car is stopping")

class ElectricCar(Car):
    def __init__(self, brand):
        self.brand = brand

class Tesla(ElectricCar):
    def __init__(self, model):
        super().__init__("Tesla")  # Call the constructor of ElectricCar
        self.model = model

tesla1 = Tesla("Model S")
print(tesla1.brand)  # Output: Tesla
print(tesla1.model)  # Output: Model S
tesla1.start()  # Output: Car is starting