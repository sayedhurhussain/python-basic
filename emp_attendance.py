employee_name = input("Enter employee name: ")

check_in = int(input("Enter check-in hour (0-23): "))

print("\n===== Employee Attendance =====")

print(f"Employee: {employee_name}")

if check_in < 0 or check_in > 23:
    print("Invalid check-in time.")

elif check_in <= 9:
    print("Status: Present")

elif check_in <= 10:
    print("Status: Late")

else:
    print("Status: Absent")