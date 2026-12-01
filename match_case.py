# Match-Case Statement
# Python introduced match-case in Python 3.10.

# It is similar to the switch statement in PHP.

role = input("Enter your role: ").lower()

match role:

    case "admin":
        print("Full access granted.")

    case "manager":
        print("Manager access granted.")

    case "employee":
        print("Employee access granted.")

    case _:
        print("Invalid role.")