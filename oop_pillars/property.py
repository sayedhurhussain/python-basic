# Properties with @property
# Properties allow you to access a method like an attribute while controlling how values
# are retrieved or assigned.

class Employee:

    def __init__(self, salary):
        self.salary = salary

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, value):
        if value < 0:
            raise ValueError("Salary cannot be negative")

        self._salary = value


employee = Employee(150000)

employee.salary = 180000

print(employee.salary)