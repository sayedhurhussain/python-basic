from employees.employee import Employee
from employees.salary import calculate_bonus

employee = Employee("Sayed", "IT")

employee.display()

bonus = calculate_bonus(100000)

print(f"Bonus: {bonus}")