class Animal:
    def __init__(self, name):
        self.name= name

    def display_info(self):
        print(f"Animal Name: {self.name}")

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed    

animal = Dog("Dog","breed")
animal.display_info()