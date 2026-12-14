import json
from pathlib import Path

from student import Student


class FileHandler:
    def __init__(self):
        BASE_DIR = Path(__file__).resolve().parent
        self.file_path = BASE_DIR / "data" / "students.json"
        self.file_path.parent.mkdir(parents=True, exist_ok=True)

    def save_students(self, students):
        """Serialize: convert Student objects into dictionaries and save as JSON."""
        students_data = []

        for student in students:
            student_dict = {
                "student_id": student.student_id,
                "name": student.name,
                "age": student.age,
                "marks": student.marks,
            }
            students_data.append(student_dict)

        with self.file_path.open("w", encoding="utf-8") as file:
            json.dump(students_data, file, indent=4)

        print("Student records saved successfully.")

    def load_students(self):
        """Deserialize: read the JSON file and recreate Student objects."""
        try:
            with self.file_path.open("r", encoding="utf-8") as file:
                students_data = json.load(file)

            students = []
            for student_data in students_data:
                student = Student(
                    student_data["student_id"],
                    student_data["name"],
                    student_data["age"],
                    student_data["marks"],
                )
                students.append(student)

            return students

        except FileNotFoundError:
            print("Student data file not found. Starting with an empty list.")
            return []
        except json.JSONDecodeError:
            print("Student data file is empty or corrupted. Starting with an empty list.")
            return []


# Temporary test - runs only when file_handler.py is executed directly
if __name__ == "__main__":
    from manager import StudentManager

    manager = StudentManager()
    file_handler = FileHandler()

    manager.add_student(Student("ST001", "Alex", 22, [75, 80, 65]))
    manager.add_student(Student("ST002", "Sam", 20, [60, 70, 80]))

    file_handler.save_students(manager.students)

    loaded_students = file_handler.load_students()

    print("\nLoaded Students:")
    for student in loaded_students:
        student.display_details()
        print("-" * 30)