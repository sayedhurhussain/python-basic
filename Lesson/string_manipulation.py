# Exercise 3: String Manipulation
# Given:
# text = "  learning python is interesting  "


# Perform:
# 1. Remove extra spaces.
# 2. Convert to uppercase.
# 3. Convert to title case.
# 4. Count the total characters.
# 5. Replace interesting with powerful.
# 6. Check whether the string starts with learning.

text = "  learning python is interesting  "

clean_text = text.strip()

print(clean_text)
print(clean_text.upper())
print(clean_text.title())
print(len(clean_text))
print(clean_text.replace("interesting", "powerful"))
print(clean_text.startswith("learning"))