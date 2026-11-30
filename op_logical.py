# Logical Operators

# and operator
age = 25
has_license = True

if age >= 18 and has_license:
    print("You can drive.")
else:
    print("You cannot drive.")

# or operator
is_admin = False
is_manager = True

if is_admin or is_manager:
    print("Access granted.")
else:
    print("Access denied.")

# not operator
is_authenticated = False

if not is_authenticated:
    print("Please login first.")
else:
    print("Welcome!")
