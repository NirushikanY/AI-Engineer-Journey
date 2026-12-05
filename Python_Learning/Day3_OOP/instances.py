class Employee:
    company = "ABC Technologies"

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


employee1 = Employee("John", 150000)
employee2 = Employee("Sarah", 180000)

print(employee1.company)
print(employee2.company)

Employee.company = "XYZ Solutions"

print(employee1.company)
print(employee2.company)