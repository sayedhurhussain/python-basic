# Type Casting & type conversion 
# type casting is the process of converting a variable from one data type to another. In Python, we can use built-in functions like int(), float(), str(), etc., to perform type casting.
# type conversion done by the interpreter automatically is called implicit type conversion or coercion. In this case, the interpreter converts one data type to another without any user involvement. For example, if we add an integer and a float, the interpreter will automatically convert the integer to a float before performing the addition.

age = input("Enter your age: ")

new_age = int(age) + 1
print(new_age)

# type conversion example
print(1+2.5)

# type casting example
print(1+int(2.5))