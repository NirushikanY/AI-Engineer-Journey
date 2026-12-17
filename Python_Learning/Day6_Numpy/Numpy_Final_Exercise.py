import numpy as np

marks = np.array([
    [75, 80, 65],
    [55, 60, 70],
    [90, 85, 95],
    [35, 45, 50]
])

print("Marks array:")
print(marks)
print("Shape:", marks.shape)
print("Total elements:", marks.size)
print("Number of dimensions:", marks.ndim)

student_averages = np.mean(marks, axis=1)
print("Student averages:")
print(np.round(student_averages, 2))

highest_marks = np.max(marks, axis=1)
lowest_marks = np.min(marks, axis=1)

print("Highest marks:", highest_marks)
print("Lowest marks:", lowest_marks)

results = np.where(student_averages >= 50, "Pass", "Fail")

print("Student results:")
print(results)

passed_count = np.sum(results == "Pass")
failed_count = np.sum(results == "Fail")

print("Passed students:", passed_count)
print("Failed students:", failed_count)

overall_average = np.mean(marks)

print("Overall class average:", round(overall_average, 2))