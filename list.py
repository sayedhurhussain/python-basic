# List is mutable, ordered collection of items. It can contain elements of different data types.

marks = [98, 67, 45, 89, 78, 56, 90, 'A', 92.5]

print(marks, type(marks))

# length of the list
print("Length of the list:", len(marks))

# Indexing
print("First element:", marks[-1])

# Slicing
print("Sliced list:", marks[2:5])

# Adding elements to the list
marks.append(100)
print("List after appending:", marks)

# Inserting elements at a specific index
marks.insert(2, 75)
print("List after inserting:", marks)

# Removing elements from the list
marks.remove(45)
print("List after removing:", marks)

# Popping elements from the list
popped_element = marks.pop()
print("Popped element:", popped_element)
print("List after popping:", marks)

# Sorting the list (only works if all elements are of the same data type)
numeric_marks = [98, 67, 45, 89, 78, 56, 90, 92.5]
numeric_marks.sort()
print("Sorted numeric marks:", numeric_marks)

# Reversing the list
numeric_marks.reverse()
print("Reversed numeric marks:", numeric_marks)

# Copying the list
marks_copy = marks.copy()
print("Copied list:", marks_copy)

# Clearing the list
marks.clear()
print("List after clearing:", marks)