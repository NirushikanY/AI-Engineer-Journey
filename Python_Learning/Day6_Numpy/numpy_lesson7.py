import numpy as np

marks = np.array([25, 45, 60, 35, 80, 90, 30])



results = np.where(marks >= 50, "Pass", "Fail")
updated_marks = np.where(marks < 40, marks + 10, marks)

print("Original marks:", marks)
print("Results:", results)
print("Updated marks:", updated_marks)



numbers = np.array([45, 60, 45, 80, 90, 60, 75, 80, 45])
unique_marks = np.unique(marks)
print("Unique marks:", unique_marks)
print("Number of unique marks:", len(unique_marks))



