name = "John Doe"

Grade = "A"


# String Operations
print(name)
print(name.upper())
print(name.lower())
print(name.title())
print(name.swapcase())

# Find
print(name.find("ohn"))
print(name.find("Smith"))

# Replace
print(name.replace("Doe", "Smith"))

# Check for Presence
print("o" in name)


# Reversed Words
# Ture, False, in, while, for, break, continue, pass, def, return, class, import, from, as, if, elif, else, try, except, finally, raise, with, lambda
# True = "abc"

# Split
skills = "PHP,Laravel,Python,Node.js"

result = skills.split(",")

print(result)
print(type(result))

# Startswith and Endswith
filename = "document.pdf"

print(filename.startswith("document"))
print(filename.endswith(".pdf"))