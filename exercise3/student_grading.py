# Exercise 3: Student Grading System
# Take marks from the user.

# Requirements:
# Marks	Grade
# 90–100	A+
# 80–89	A
# 70–79	B
# 60–69	C
# 50–59	D
# Below 50	Fail


# Also handle marks below 0 or above 100.

marks = int(input("Enter your marks: "))

if marks < 0 or marks > 100:
    print("Invalid marks. Please enter a value between 0 and 100.")
elif marks >= 90:
    print("Grade: A+")
elif marks >= 80:
    print("Grade: A")
elif marks >= 70:
    print("Grade: B")
elif marks >= 60:
    print("Grade: C")
elif marks >= 50:
    print("Grade: D")
else:
    print("Grade: Fail")