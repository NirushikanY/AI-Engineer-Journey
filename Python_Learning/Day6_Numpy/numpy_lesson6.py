# Statistics along axes
# Rows = students, columns = subjects

import numpy as np

marks = np.array([
    [55, 70, 85],
    [65, 75, 80],
    [90, 85, 95],
    [40, 60, 50]
])

print("Marks (rows = students, columns = subjects):")
print(marks)
print("Shape:", marks.shape)
print()

# axis=1 -> calculate across each row     (one result per student)
# axis=0 -> calculate down each column    (one result per subject)

print("1. Total marks per student:  ", np.sum(marks, axis=1))
print("2. Average marks per student:", np.mean(marks, axis=1))
print("3. Total marks per subject:  ", np.sum(marks, axis=0))
print("4. Average marks per subject:", np.mean(marks, axis=0))
print("5. Highest mark per student: ", np.max(marks, axis=1))
print("6. Lowest mark per subject:  ", np.min(marks, axis=0))
