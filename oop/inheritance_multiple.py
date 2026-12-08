# Multiple inheritance

class A:
    varA = "Class A variable"

class B:
    varB = "Class B variable"

class C(A, B):
    varC = "Class C variable"

c1 = C()
print(c1.varA)  # Accessing variable from class A
print(c1.varB)  # Accessing variable from class B
print(c1.varC)  # Accessing variable from class C