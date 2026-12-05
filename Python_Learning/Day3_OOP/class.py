class Student:
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    def displayInfo(self):
        print(f"Name: {self.name}, Age: {self.age}, Course: {self.course}")


Student1= Student("Nirushikan",24,"AI Engineering");

Student1.displayInfo()

# Exercise 2 - Create an Employee class

class Employee:
    def __init__(self, employee_name, employee_id, monthly_salary):
        self.employee_name = employee_name
        self.employee_id = employee_id
        self.monthly_salary = monthly_salary

    def display_details(self):
        print("Employee Name:", self.employee_name)
        print("Employee ID:", self.employee_id)
        print("Monthly Salary:", self.monthly_salary)


employee1 = Employee("John", 101, 150000)
employee1.display_details()