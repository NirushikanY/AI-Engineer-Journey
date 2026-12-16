from manager import StudentManager
from student import Student
from file_handler import FileHandler

# Create application objects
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

    # Improvement 3: empty Student ID
    if not student_id:
        print("Student ID cannot be empty.")
        return

    name = input("Enter Student Name: ").strip()

    if not name:
        print("Student Name cannot be empty.")
        return

    if manager.find_student(student_id) is not None:
        print(f"Student with ID {student_id} already exists.")
        return

    try:
        age = int(input("Enter Student Age: ").strip())
        marks_input = input("Enter Student Marks (comma-separated): ").strip()

        # Improvement 1: explicitly check that marks were entered
        if not marks_input:
            print("Marks cannot be empty. Enter at least one mark.")
            return

        # No filtering here: any non-number makes int() raise ValueError
        marks = [int(mark.strip()) for mark in marks_input.split(",")]
    except ValueError:
        print("Invalid input. Age and marks must be whole numbers.")
        return

    # Improvement 1: age validation
    if age <= 0:
        print("Age must be greater than zero.")
        return

    # Improvement 2: marks validation
    if any(mark < 0 or mark > 100 for mark in marks):
        print("Marks must be between 0 and 100.")
        return

    # Create the student, add to the manager, and save - exactly once
    new_student = Student(student_id, name, age, marks)
    if manager.add_student(new_student):      # True only if it was really added
        file_handler.save_students(manager.students)


def display_all_students():
    """Display all registered students."""
    manager.display_all_students()


def find_student():
    """Find a student using their ID."""
    # Ask the user to enter Student ID
    student_id = input("Enter Student ID to search: ").strip()

    if not student_id:
        print("Student ID cannot be empty.")
        return

    # Search for the student
    student = manager.find_student(student_id)

    # Check whether the student exists
    if student is None:
        print("Student not found.")
    else:
        # Display student details if found
        print("\nStudent found:\n")
        student.display_details()


def update_student():
    """Update an existing student."""
    # 1. Ask the user for Student ID
    student_id = input("Enter Student ID to update: ").strip()

    if not student_id:
        print("Student ID cannot be empty.")
        return

    # 2. Search for the student using manager.find_student()
    student = manager.find_student(student_id)

    # 3. Check whether the student exists
    if student is None:
        # 4. Display a message if the student is not found
        print("Student not found.")
        return

    # Show the current details
    print("\nCurrent details:\n")
    student.display_details()
    print("\nPress Enter to keep the current value.\n")

    # 5. Ask for new details (blank input keeps the old value)
    new_name = input("Enter new name: ").strip()
    new_age_input = input("Enter new age: ").strip()
    new_marks_input = input("Enter new marks (comma-separated): ").strip()

    # Start from the current values, then replace only what was typed
    name = student.name
    age = student.age
    marks = student.marks

    try:
        if new_name:
            name = new_name
        if new_age_input:
            age = int(new_age_input)
        if new_marks_input:
            marks = [int(mark.strip()) for mark in new_marks_input.split(",")]
    except ValueError:
        print("Invalid input. Age and marks must be whole numbers. No changes made.")
        return

    # Improvement 1: age validation
    if age <= 0:
        print("Age must be greater than zero. No changes made.")
        return

    # Improvement 2: marks validation
    if any(mark < 0 or mark > 100 for mark in marks):
        print("Marks must be between 0 and 100. No changes made.")
        return

    # Update the existing student object, then save to students.json
    manager.update_student(student_id, name, age, marks)
    file_handler.save_students(manager.students)

    print("\nUpdated details:\n")
    student.display_details()


def delete_student():
    """Delete a student using their ID."""
    # Ask for Student ID
    student_id = input("Enter Student ID to delete: ").strip()

    if not student_id:
        print("Student ID cannot be empty.")
        return

    # Search for the student
    student = manager.find_student(student_id)

    # Check whether the student exists
    if student is None:
        print("Student not found.")
        return

    # Show who is about to be deleted
    print("\nStudent to delete:\n")
    student.display_details()

    # Ask for deletion confirmation
    confirm = input("\nAre you sure you want to delete this student? (y/n): ").strip().lower()

    if confirm in ("y", "yes"):
        # Delete the student if confirmed
        manager.delete_student(student_id)

        # Save updated records to JSON
        file_handler.save_students(manager.students)
    elif confirm in ("n", "no"):
        print("Deletion cancelled.")
    else:
        print("Invalid confirmation. Deletion cancelled.")


def main():
    """Run the Student Management System."""
    print(f"Loaded {len(manager.students)} students from file.")

    while True:
        display_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            display_all_students()
        elif choice == "3":
            find_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Exiting the Student Management System. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()