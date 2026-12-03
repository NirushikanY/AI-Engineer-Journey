# Student Management System (with improvements)


# ---------- Reusable functions ----------

def calculate_performance(marks):
    """Challenge 3: calculate and RETURN the results for a list of marks."""
    total = sum(marks)
    average = total / len(marks)
    highest = max(marks)
    lowest = min(marks)

    return {
        "total": total,
        "average": average,
        "highest": highest,
        "lowest": lowest,
    }


def calculate_grade(average):
    """Challenge 1: turn an average mark into a grade."""
    if average >= 75:
        return "A"
    elif average >= 65:
        return "B"
    elif average >= 50:
        return "C"
    else:
        return "F"


def display_student(student):
    print("Name:", student["name"])
    print("Age:", student["age"])
    print("Course:", student["course"])
    print("Enrollment Status:", student["enrolled"])
    print()
    print("Subject Marks:")
    print(student["marks"])


def display_performance(marks):
    result = calculate_performance(marks)      # use the returned dictionary
    grade = calculate_grade(result["average"])

    print("Total Marks:", result["total"])
    print("Average Marks:", result["average"])
    print("Highest Mark:", result["highest"])
    print("Lowest Mark:", result["lowest"])
    print("Grade:", grade)


# ---------- Data ----------

# Challenge 2: a second student. Each student dictionary now also holds
# its own marks list, and all students live together in one list.
students = [
    {
        "name": "Nirushikan",
        "age": 24,
        "course": "Software Engineering",
        "enrolled": True,
        "marks": [75, 80, 90, 65, 85],
    },
    {
        "name": "Anjali",
        "age": 22,
        "course": "Data Science",
        "enrolled": True,
        "marks": [60, 55, 70, 48, 62],
    },
]


# ---------- Main program ----------

print("=" * 32)
print("     STUDENT MANAGEMENT SYSTEM")
print("=" * 32)

for student in students:          # repeat the same steps for every student
    print()
    print("Student Information")
    print()
    display_student(student)
    print()
    print("-" * 32)
    print("     ACADEMIC PERFORMANCE")
    print("-" * 32)
    print()
    display_performance(student["marks"])
    print()

# Update the first student's details
students[0]["course"] = "Artificial Intelligence"
students[0]["enrolled"] = False

print("=" * 32)
print("     UPDATED INFORMATION")
print("=" * 32)
print()
display_student(students[0])