import numpy as np

one_dimensional_array = np.array([1, 2, 3, 4, 5])
two_dimensional_array = np.array([[1, 2], [3, 4]])

marks = np.array([
    [75, 80, 90],
    [60, 65, 70],
    [85, 90, 95]
])


print("1D Array:")
print(one_dimensional_array)
print("Dimensions:", one_dimensional_array.ndim)

print("\n2D Array:")
print(marks)
print("Dimensions:", marks.ndim)
print(marks.shape)
print(marks.size)