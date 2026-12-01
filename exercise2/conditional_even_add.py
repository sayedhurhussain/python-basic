# Exercise 1: Even or Odd
# Take a number from the user.

# Requirements:
# - If divisible by 2, print Even.
# - Otherwise, print Odd.
# Hint: % operator.

number = int(input("Enter a number: "))

if number % 2 == 0:
    print("Even number")
else:
    print("Odd number")