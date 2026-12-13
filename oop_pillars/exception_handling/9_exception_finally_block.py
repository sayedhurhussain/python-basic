# 7. The finally Block
# The finally block always executes, whether an exception occurs or not.

try:
    number = int(input("Enter a number: "))
    print(number)

except ValueError:
    print("Invalid number.")

finally:
    print("Program execution completed.")