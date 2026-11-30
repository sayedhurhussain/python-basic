# Exercise 5: Word Counter
# Take a sentence from the user and calculate:
# - Total characters.
# - Total words.
# - Number of times the word Python appears.
# Hint: Use len(), split(), and count().

sentence = input("Enter a sentence: ")

total_characters = len(sentence)

words = sentence.split()

total_words = len(words)

python_count = sentence.lower().count("python")

print(f"Total characters: {total_characters}")
print(f"Total words: {total_words}")
print(f"Number of times Python appears: {python_count}")