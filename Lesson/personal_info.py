# Exercise 1: Personal Information
# Take the following information from the user:
# - Name
# - Age
# - City
# - Profession
# Display everything using f-strings.

name = input("Enter your name: ")
age = int(input("Enter your age: "))
city = input("Enter your city: ")
profession = input("Enter your profession: ")

print("\n===== User Information =====")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"City: {city}")
print(f"Profession: {profession}")