from manager import StudentManager
from student import Student
from file_handler import FileHandler

#create application objects
manager = StudentManager()
file_handler = FileHandler()
manager.students = file_handler.load_students()  # Load students from file

def display_menu():
    """Display the main menu."""
    print("\nStudent Management System")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Find Student by ID")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")


def add_student():
    """Add a new student."""

    student_id = input("Enter Student ID: ").strip()
    name = input("Enter Student Name: ").strip()

    if not student_id or not name:
        print("Student ID and Name cannot be empty.")
        return

    if manager.find_student(student_id):
        print(f"Student with ID {student_id} already exists.")
        return

    try:
        age = int(input("Enter Student Age: ").strip())

        if age <= 0:
            print("Age must be greater than zero.")
            return

        marks_input = input(
            "Enter Student Marks (comma-separated): "
        ).strip()

        marks = [
            int(mark.strip())
            for mark in marks_input.split(",")
        ]

        if not marks:
            print("Please enter at least one mark.")
            return

        if any(mark < 0 or mark > 100 for mark in marks):
            print("Marks must be between 0 and 100.")
            return

        new_student = Student(student_id, name, age, marks)

        manager.add_student(new_student)
        print("DEBUG - Students:", len(manager.students))

        file_handler.save_students(manager.students)

        print(f"Student {name} added successfully.")

    except ValueError:
        print("Invalid input. Age and marks must be whole numbers.")

def display_all_students():
    """Display all students."""
    manager.display_all_students()

def find_student():
    """Find a student by ID."""
    student_id = input("Enter Student ID to Find: ").strip()

    student = manager.find_student(student_id)

    if student is None:
        print(f"Student with ID {student_id} not found.")
    else:
        print("\nStudent found\n")
        student.display_details()    

print(f"Loaded {len(manager.students)} students from file.")

while True:
    display_menu()
    choice = input("Enter your choice (1-6):")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_all_students()    
    elif choice == "3":
        find_student()    
    elif choice in ("4", "5"):
        print("Feature coming soon.")
    elif choice == "6":
        print("Exiting the Student Management System. Goodbye!")
        break    
    else:
        print("Invalid choice. Please enter a number from 1 to 6.")