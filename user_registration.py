print("===== User Registration =====")

name = input("Enter your name: ").strip().title()

email = input("Enter your email: ").strip().lower()

age = int(input("Enter your age: "))

profession = input("Enter your profession: ").strip().title()

print("\n===== Registration Details =====")

print(f"Name: {name}")
print(f"Email: {email}")
print(f"Age: {age}")
print(f"Profession: {profession}")

print(f"\nWelcome {name}! Your registration is successful.")
