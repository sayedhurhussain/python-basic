employee = {
    "name": "Ali",
    "salary": 50000
}

try:
    print(employee["email"])

except KeyError:
    print("Email not found.")