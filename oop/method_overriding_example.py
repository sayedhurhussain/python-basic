class Animal:
    def speak(self):
        return "The animal makes a sound."

class Dog(Animal):
    # Overriding the parent's speak() method
    def speak(self):
        return "The dog barks."

generic_animal = Animal()
dog = Dog()

print(generic_animal.speak())  # Output: The animal makes a sound.
print(dog.speak())             # Output: The dog barks.
