# NumPy Exercise 3 - Arithmetic, comparison and filtering

import numpy as np

numbers = np.array([10, 20, 30, 40, 50])
print("Numbers:", numbers)
print()

# Exercise 1 - Arithmetic (applied to every element)
print("Exercise 1 - Arithmetic")
print("Plus 5:       ", numbers + 5)
print("Times 3:      ", numbers * 3)
print("Divided by 2: ", numbers / 2)
print()

# Exercise 2 - Comparison (gives True/False for every element)
print("Exercise 2 - Comparison")
print(">= 30 (True/False):", numbers >= 30)
print("Numbers >= 30:     ", numbers[numbers >= 30])
print("< 30 (True/False): ", numbers < 30)
print("Numbers < 30:      ", numbers[numbers < 30])
print()

# Exercise 3 - Filtering with a boolean mask
print("Exercise 3 - Filtering")
filtered_numbers = numbers[numbers > 25]
print("filtered_numbers (> 25):", filtered_numbers)