# B. Class Method
# Uses @classmethod and receives the class as cls.

class Employee:

    company = "Smart Solutions"

    @classmethod
    def change_company(cls, name):
        cls.company = name


Employee.change_company("SST")

print(Employee.company)