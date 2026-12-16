# NumPy Exercise 1 - Creating arrays

import numpy as np

# 1. An array containing five zeros
zeros_array = np.zeros(5)

# 2. An array containing seven ones
ones_array = np.ones(7)

# 3. Numbers from 10 to 50, increasing by 10
# The stop value is excluded, so we use 60 to include 50
range_array = np.arange(10, 60, 10)

# 4. Six evenly spaced numbers between 0 and 100 (both ends included)
linspace_array = np.linspace(0, 100, 6)

print("1. Five zeros:     ", zeros_array)
print("2. Seven ones:     ", ones_array)
print("3. 10 to 50 by 10: ", range_array)
print("4. Six evenly spaced:", linspace_array)

print()
print("Data types:")
print("zeros:   ", zeros_array.dtype)
print("ones:    ", ones_array.dtype)
print("arange:  ", range_array.dtype)
print("linspace:", linspace_array.dtype)