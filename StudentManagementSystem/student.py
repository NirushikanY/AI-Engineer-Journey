# student.py - the Student class


class Student:
    def __init__(self, student_id, name, age, marks):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.marks = marks

    def calculate_average(self):
        """Return the average of the marks (0 if there are no marks)."""
        if len(self.marks) == 0:
            return 0
        return sum(self.marks) / len(self.marks)

    def check_result(self):
        """Return 'Pass' if the average is 40 or more, otherwise 'Fail'."""
        if self.calculate_average() >= 40:
            return "Pass"
        else:
            return "Fail"

    def display_details(self):
        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Marks:", self.marks)
        print(f"Average: {self.calculate_average():.2f}")
        print("Result:", self.check_result())


# This block runs only when student.py is executed directly,
# not when another file imports it.
if __name__ == "__main__":
    alex = Student("ST001", "Alex", 22, [75, 80, 65])
    alex.display_details()
    print()
    sam = Student("ST002", "Sam", 20, [30, 35, 40])
    sam.display_details()