# Exercise 4 - Practice super()

class Employee:
    def __init__(self, employee_name, employee_id, monthly_salary):
        self.employee_name = employee_name
        self.employee_id = employee_id
        self.monthly_salary = monthly_salary

    def display_details(self):
        print("Employee Name:", self.employee_name)
        print("Employee ID:", self.employee_id)
        print("Monthly Salary:", self.monthly_salary)


class Developer(Employee):
    def __init__(self, employee_name, employee_id, monthly_salary, programming_language):
        super().__init__(employee_name, employee_id, monthly_salary)  # parent sets the first 3
        self.programming_language = programming_language              # new attribute

    def display_details(self):
        super().display_details()   # reuse the parent's printing
        print("Programming Language:", self.programming_language)


developer = Developer("Nirushikan", 201, 200000, "Python")
developer.display_details()