class Student:
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    def displayInfo(self):
        print(f"Name: {self.name}, Age: {self.age}, Course: {self.course}")


Student1= Student("Nirushikan",24,"AI Engineering");

Student1.displayInfo()