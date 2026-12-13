try:
    number = int(input("Enter a number: "))

except ValueError:
    print("Invalid number.")

else:
    print("Your number is:", number)
    print("Operation completed successfully.")