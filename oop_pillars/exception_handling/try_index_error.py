skills = ["PHP", "Laravel", "Python"]

try:
    print(skills[5])

except IndexError:
    print("Skill does not exist.")