import calculator
from student import get_student_name, calculate_average, check_result


from utilities.greetings import say_hello

say_hello("Nirushikan")

marks = [75, 80, 65, 90, 85]

name = get_student_name()
average = calculate_average(marks)
result = check_result(average)

print("Student Name:", name)
print("Average Marks:", average)
print("Result:", result)

print("Addition:", calculator.add(20, 10))
print("Subtraction:", calculator.subtract(20, 10))
print("Multiplication:", calculator.multiply(20, 10))
print("Division:", calculator.divide(20, 10))
print("Division by zero:", calculator.divide(20, 0))