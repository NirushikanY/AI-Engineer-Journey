import numpy as np

marks = np.array([
    [75, 80, 90],
    [60, 65, 70],
    [85, 90, 95]
])

print("Marks array:")
print(marks)
print()

# 1. First student's complete marks (row 0)
print("1. First student's marks:      ", marks[0])

# 2. Second student's third mark (row 1, column 2)
print("2. Second student's third mark:", marks[1, 2])

# 3. All students' second-column marks (every row, column 1)
print("3. Second-column marks:        ", marks[:, 1])

# 4. First two students' complete marks (rows 0 and 1)
print("4. First two students' marks:")
print(marks[:2])

# 5. Last student's complete marks (last row)
print("5. Last student's marks:       ", marks[-1])