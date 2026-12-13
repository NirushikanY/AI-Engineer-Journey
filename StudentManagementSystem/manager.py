from student import Student

class StudentManager:

    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)
        print(f"Student {student.name} {student.student_id} added successfully.")

    def display_students(self):
        if len(self.students) == 0:
            print("No students found.")
            return 
        for student in self.students:
            student.display_details()   


    def find_student(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                return student
        return None         


