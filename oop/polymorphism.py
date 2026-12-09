class Dog:
    def speak(self):
        return "Woof!"

class Cat:
    def speak(self):
        return "Meow!"

class Cow:
    def speak(self):
        return "Moo!"

for animal in (Dog(), Cat(), Cow()):
    print(animal.speak())
# Woof!
# Meow!
# Moo!