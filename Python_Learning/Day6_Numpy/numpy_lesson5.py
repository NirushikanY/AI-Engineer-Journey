# NumPy Statistics on student marks

import numpy as np

marks = np.array([55, 78, 91, 43, 67, 88, 72])

print("Marks:", marks)
print()

print("1. Total marks:        ", np.sum(marks))
print("2. Average marks:      ", np.mean(marks))
print("3. Median marks:       ", np.median(marks))
print("4. Highest mark:       ", np.max(marks))
print("5. Lowest mark:        ", np.min(marks))
print("6. Standard deviation: ", np.std(marks))
print("7. Variance:           ", np.var(marks))

# Bonus: how many students scored 70 or above
count_70_plus = np.sum(marks >= 70)
print()
print("Bonus - students with 70 or above:", count_70_plus)

# Cleaner display with rounding
print()
print("Rounded to 2 decimal places:")
print("Average:            ", round(float(np.mean(marks)), 2))
print("Standard deviation: ", round(float(np.std(marks)), 2))
print("Variance:           ", round(float(np.var(marks)), 2))