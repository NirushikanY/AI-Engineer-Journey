# Exercise 1 - Animal sounds (method overriding)

class Animal:
    def __init__(self, name):
        self.name = name

    def make_sound(self):
        print(f"{self.name} makes a sound")


class Dog(Animal):
    def make_sound(self):
        print(f"{self.name} says Woof!")


class Cat(Animal):
    def make_sound(self):
        print(f"{self.name} says Meow!")


dog = Dog("Buddy")
cat = Cat("Whiskers")

dog.make_sound()
cat.make_sound()