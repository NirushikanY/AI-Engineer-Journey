import numpy as np

marks = np.array([
    [55, 65, 75],
    [60, 70, 80],
    [45, 85, 90]
])

bonus = np.array([5, 10, 15])

print("Marks shape:", marks.shape)
print("Bonus shape:", bonus.shape)

updated_marks = marks + bonus

print("Updated marks:")
print(updated_marks)
print("Updated marks shape:", updated_marks.shape)