# Exercise 4: Email Validator (Basic)
# Take an email address from the user.

# Check:
# - Whether it contains @.
# - Whether it ends with .com.
# - Remove unnecessary spaces.
# - Convert it to lowercase.
# Hint: Use strip(), lower(), find(), and endswith().

email = input("Enter your email: ").strip().lower()

is_valid = "@" in email and email.endswith(".com")

print("\n===== Email Validation =====")
print(f"Email: {email}")
print(f"Email is valid: {is_valid}")