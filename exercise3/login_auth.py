# Exercise 4: Login Authentication
# Create a simple login system.

# Requirements:
# - Ask for email.
# - Ask for password.
# - Check whether the email is admin@gmail.com.
# - Check whether the password is admin123.
# - If both match, show Login Successful.
# - Otherwise, show an appropriate error.

email = input("Enter your email: ").strip().lower()
password = input("Enter your password: ")

if email == "admin@gmail.com" and password == "admin123":
    print("Login Successful.")
else:
    print("Invalid email or password.")