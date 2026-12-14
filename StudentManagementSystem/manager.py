# manager.py - manages a collection of Student objects

from student import Student


class StudentManager:
    def __init__(self):
        self.students = []          # holds Student objects

    def add_student(self, student):
        """Add a Student object to the list."""
        self.students.append(student)
        print(f"Student {student.name} ({student.student_id}) added.")

    def display_all_students(self):
        """Display the details of every student."""
        if len(self.students) == 0:
            print("No students found.")
            return

        for student in self.students:
            student.display_details()
            print("-" * 30)

    def find_student(self, student_id):
        """Return the Student with this ID, or None if not found."""
        for student in self.students:
            if student.student_id == student_id:
                return student
        return None

    def update_student(self, student_id, name, age, marks):
        """Update a student's name, age and marks."""
        student = self.find_student(student_id)

        if student is None:
            print(f"Student with ID {student_id} not found.")
            return

        student.name = name
        student.age = age
        student.marks = marks
        print(f"Student {student_id} updated successfully.")

    def delete_student(self, student_id):
        """Remove a student from the list."""
        student = self.find_student(student_id)

        if student is None:
            print(f"Student with ID {student_id} not found.")
            return

        self.students.remove(student)
        print(f"Student {student_id} deleted successfully.")


# Quick test - runs only when manager.py is executed directly
if __name__ == "__main__":
    manager = StudentManager()

    manager.add_student(Student("ST001", "Alex", 22, [75, 80, 65]))
    manager.add_student(Student("ST002", "Sam", 20, [30, 35, 40]))
    manager.add_student(Student("ST003", "Maya", 21, [90, 85, 95]))

    print("\n--- Update ST002 ---")
    manager.update_student("ST002", "Samuel", 21, [60, 70, 80])
    manager.find_student("ST002").display_details()

    print("\n--- Update missing student ---")
    manager.update_student("ST999", "Ghost", 30, [50, 50, 50])

    print("\n--- Delete ST001 ---")
    manager.delete_student("ST001")

    print("\n--- Delete missing student ---")
    manager.delete_student("ST001")

    print("\n--- Remaining students ---")
    manager.display_all_students()