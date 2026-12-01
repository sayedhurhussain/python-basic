# Exercise 2: Age Eligibility
# Take the user's age.

# Requirements:
# - Below 13: Child.
# - 13–19: Teenager.
# - 20–59: Adult.
# - 60 or above: Senior Citizen.
# Also handle negative ages.

age = int(input("Enter your age: "))

if age < 0:
    print("Invalid age. Age cannot be negative.")
elif age < 13:
    print("You are a Child.")
elif age <= 19:
    print("You are a Teenager.")
elif age <= 59:
    print("You are an Adult.")
else:
    print("You are a Senior Citizen.")