from abc import ABC, abstractmethod


# ============================================================
# 1. ABSTRACTION
# An abstract class cannot be instantiated directly.
# It defines a blueprint for other classes.
# ============================================================
class Vehicle(ABC):
    """Abstract base class representing a generic vehicle."""

    # Class variable (shared across all instances)
    total_vehicles = 0

    # Constructor (dunder method __init__)
    def __init__(self, brand: str, model: str):
        # 2. ENCAPSULATION
        # Protected attributes (single underscore) - internal use hint
        self._brand = brand
        self._model = model
        # Private attribute (double underscore) - name mangling
        self.__engine_number = self.__generate_engine_number()

        Vehicle.total_vehicles += 1  # Update class variable

    # Private helper method (encapsulation)
    def __generate_engine_number(self):
        import random
        return f"ENG-{random.randint(10000, 99999)}"

    # 3. ABSTRACT METHOD
    # Must be implemented by any concrete subclass
    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass

    # Property (getter) - controlled access to private attributes
    @property
    def engine_number(self):
        """Expose engine number via a read-only property."""
        return self.__engine_number

    # Property with setter
    @property
    def brand(self):
        return self._brand

    @brand.setter
    def brand(self, value):
        if not value:
            raise ValueError("Brand cannot be empty")
        self._brand = value

    # Class method - works with the class itself (not instances)
    @classmethod
    def get_total_vehicles(cls):
        return cls.total_vehicles

    # Static method - utility that doesn't need instance or class
    @staticmethod
    def is_valid_brand(brand: str) -> bool:
        return isinstance(brand, str) and len(brand) > 1

    # Dunder methods (magic methods)
    def __str__(self):
        return f"{self._brand} {self._model}"

    def __repr__(self):
        return f"{self.__class__.__name__}(brand={self._brand!r}, model={self._model!r})"


# ============================================================
# 4. INHERITANCE
# Car inherits from Vehicle and MUST implement abstract methods.
# ============================================================
class Car(Vehicle):
    """Concrete class inheriting from Vehicle."""

    def __init__(self, brand: str, model: str, doors: int = 4):
        # super() calls the parent class constructor
        super().__init__(brand, model)
        self.doors = doors
        self._is_running = False

    # Implementing the abstract methods
    def start(self):
        self._is_running = True
        return f"{self} engine started 🚗"

    def stop(self):
        self._is_running = False
        return f"{self} engine stopped"

    # 5. POLYMORPHISM
    # Same method name, different behavior than subclasses
    def describe(self):
        return f"I'm a car with {self.doors} doors."


# Another concrete subclass
class Bike(Vehicle):
    def __init__(self, brand: str, model: str, type_: str = "sport"):
        super().__init__(brand, model)
        self.type = type_

    def start(self):
        return f"{self} bike started 🏍️"

    def stop(self):
        return f"{self} bike stopped"

    # Polymorphism: overrides describe()
    def describe(self):
        return f"I'm a {self.type} bike."

    # Method Overriding example
    def __str__(self):
        return f"{self._brand} {self._model} ({self.type})"


# ============================================================
# 6. COMPOSITION (HAS-A relationship)
# A Garage "has" vehicles; it doesn't inherit from them.
# ============================================================
class Garage:
    def __init__(self):
        self._vehicles = []

    def add_vehicle(self, vehicle: Vehicle):
        if not isinstance(vehicle, Vehicle):
            raise TypeError("Only Vehicle instances can be added")
        self._vehicles.append(vehicle)

    def __iter__(self):
        return iter(self._vehicles)

    def __len__(self):
        return len(self._vehicles)

    def start_all(self):
        # Polymorphism in action: start() called on different types
        return [v.start() for v in self._vehicles]


# ============================================================
# 7. MULTIPLE INHERITANCE + MIXIN
# ============================================================
class ElectricMixin:
    """Mixin adding electric behavior."""
    def charge(self):
        return f"{self} is charging ⚡"


class ElectricCar(Car, ElectricMixin):
    """Multiple inheritance from Car and ElectricMixin."""
    def start(self):
        self._is_running = True
        return f"{self} silently powers on ⚡🚗"


# ============================================================
# DEMO / USAGE
# ============================================================
if __name__ == "__main__":
    # Objects / instances
    car = Car("Toyota", "Corolla", doors=4)
    bike = Bike("Yamaha", "R1", type_="sport")
    tesla = ElectricCar("Tesla", "Model 3", doors=4)

    # Encapsulation in action (property access)
    print("Engine number (via property):", car.engine_number)
    car.brand = "Honda"  # uses setter
    print("Brand updated:", car.brand)

    # Polymorphism: same method, different behaviors
    print(car.start())
    print(bike.start())
    print(tesla.start())

    # describe() polymorphism
    for v in (car, bike):
        print(v.describe())

    # Class & static methods
    print("Total vehicles built:", Vehicle.get_total_vehicles())
    print("Brand valid?", Vehicle.is_valid_brand("Ford"))

    # Composition
    garage = Garage()
    garage.add_vehicle(car)
    garage.add_vehicle(bike)
    garage.add_vehicle(tesla)
    print("Garage size:", len(garage))
    print("\n".join(garage.start_all()))

    # Mixin usage
    print(tesla.charge())

    # Dunder methods
    print(repr(car))         # __repr__
    print(str(bike))         # __str__