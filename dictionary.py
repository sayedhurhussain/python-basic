# Dictionary key-value pairs

marks = {"Maths": 98,
    "Science": 67,
    "English": 45,
    "History": 89,
    "Geography": 78,
    "Computer": 56,
    "Sports": 90,
    "Grade": 'A',
    "Percentage": 92.5}

print(marks, type(marks))
print("Length of the dictionary:", len(marks))
print("Value of Maths:", marks["Maths"])

print("Keys of the dictionary:", marks.keys())
print("Values of the dictionary:", marks.values())

marks["Maths"] = 100
print("Updated value of Maths:", marks["Maths"])

for key, value in marks.items():
    print(key, ":", value)