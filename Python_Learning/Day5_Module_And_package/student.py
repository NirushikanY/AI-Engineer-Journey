# student-related functions

def get_student_name():
    return "Nirushikan"


def calculate_average(marks):
    return sum(marks) / len(marks)


def check_result(average):
    if average >= 50:
        return "Passed"
    else:
        return "Failed"