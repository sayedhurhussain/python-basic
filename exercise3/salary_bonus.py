# Exercise 6: Salary Bonus Calculator
# Take an employee's salary and years of experience.

# Requirements:
# - Experience below 1 year: No bonus.
# - 1–3 years: 5% bonus.
# - 3–5 years: 10% bonus.
# - Above 5 years: 15% bonus.
# Calculate and display:
# - Employee salary.
# - Bonus percentage.
# - Bonus amount.
# - Final salary.

salary = float(input("Enter your salary: "))
experience = float(input("Enter your years of experience: "))

if salary < 0 or experience < 0:
    print("Invalid salary or experience.")

else:
    if experience < 1:
        bonus_percentage = 0
    elif experience <= 3:
        bonus_percentage = 5
    elif experience <= 5:
        bonus_percentage = 10
    else:
        bonus_percentage = 15

    bonus_amount = salary * bonus_percentage / 100
    final_salary = salary + bonus_amount

    print("\n===== Salary Details =====")
    print(f"Employee Salary: ${salary:,.2f}")
    print(f"Bonus Percentage: {bonus_percentage}%")
    print(f"Bonus Amount: ${bonus_amount:,.2f}")
    print(f"Final Salary: ${final_salary:,.2f}")