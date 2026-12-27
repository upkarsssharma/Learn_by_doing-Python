class Dog:
    def speak(self) -> str:
        return "Bhau!"

class Cat:
    def speak(self) -> str:
        return "Meow!"

for pet in (Dog(), Cat()):
    print(pet.speak())
