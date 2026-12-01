    # Exercise 5: User Role and Permission System
    # Create a program using match-case.

    # Roles:
    # Role	Permission
    # Admin	Full Access
    # Manager	Manage Users
    # Developer	Manage Projects
    # Employee	View Projects
    # Other	Access Denied

    role = input("Enter your role: ").strip().lower()

    match role:
        case "admin":
            print("Permission: Full Access")
        case "manager":
            print("Permission: Manage Users")
        case "developer":
            print("Permission: Manage Projects")
        case "employee":
            print("Permission: View Projects")
        case _:
            print("Permission: Access Denied")