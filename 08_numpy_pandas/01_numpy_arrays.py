"""
Day 5 - NumPy Arrays
----------------------
NumPy provides fast, multi-dimensional arrays for numerical work.
Unlike a plain Python list, a NumPy array has a fixed data type and
supports vectorized operations (working on the whole array at once).

Requires: pip install numpy
"""

import numpy as np

# --- Creating an array from a list ---
list_data = [10, 20, 30, 40, 50]
print(np.array(list_data))

# --- 0-Dimensional array: a single scalar value wrapped as an array ---
zero_dim = np.array(10)
print(zero_dim.ndim)  # 0 -> no dimensions, just one value
print(zero_dim)

# --- 1-Dimensional array: like a simple list ---
list_data = [10, 20, 30, 40, 50]
one_dim = np.array(list_data)
print(one_dim)

# --- 2-Dimensional array: rows and columns, like a table ---
list_data = [
    [10, 20, 30],
    [40, 50, 60]
]
two_dim = np.array(list_data)
print(two_dim)

# --- 3-Dimensional array: a "stack" of 2D tables ---
list_data = [
    [
        [10, 20, 30],
        [40, 50, 60]
    ],
    [
        [70, 80, 90],
        [45, 55, 65]
    ]
]
three_dim = np.array(list_data)
print(three_dim)

# --- Accessing values by index ---
print(f"1-D Array:{one_dim[2]} ")               # index 2 -> 30
print(f"2D Array: {two_dim[1, 1]}")              # row 1, col 1 -> 50
print(f"2D Array: {two_dim[1, 2]}")              # row 1, col 2 -> 60
print(f"3D Array:{three_dim[1, 0, 2]}")          # block 1, row 0, col 2 -> 90
print(f"3D Array:{three_dim[0, 1, 1]}")          # block 0, row 1, col 1 -> 50

# --- Data types of NumPy arrays ---
np_array = np.array([10, 20, 30])
print(np_array.dtype)  # int64 (or similar) - numbers

np_array_chr = np.array(['a', 'B', 'C'])
print(np_array_chr.dtype)  # '<U1' - unicode string of length 1

np_array_str = np.array(["ABC", "Bcd", "CcA"])
print(np_array_str.dtype)  # '<U3' - unicode string of length 3

# --- Forcing a specific data type conversion ---
str_a = np.array([1, 2, 3, 4, 5], dtype='S')  # convert numbers to byte-strings
print(str_a)

# --- Shape: how many elements along each dimension ---
print(f"two dimensional array shape:{two_dim.shape}")     # (2, 3) -> 2 rows, 3 cols
print(f"three dimensional array shape:{three_dim.shape}")  # (2, 2, 3)

# --- Reshaping: change the array's dimensions without changing its data ---
np_arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])
np_arr_re = np_arr.reshape(4, 3)  # 1D (12 values) -> 2D (4 rows x 3 cols)
print(np_arr_re)

np_arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])
np_arr_re1 = np_arr.reshape(2, 2, 3)  # 1D -> 3D
print(np_arr_re1)

np_arr_re2 = np_arr_re1.reshape(-1)  # -1 means "flatten back to 1D automatically"
print(np_arr_re2)

# --- nditer: iterate through every single element, regardless of dimensions ---
list_data = [
    [
        [10, 20, 30],
        [40, 50, 60]
    ],
    [
        [70, 80, 90],
        [45, 55, 65]
    ]
]
three_dim = np.array(list_data)
for x in np.nditer(three_dim):
    print(x)

# --- Concatenate: join two arrays together ---
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])
r_arr = np.concatenate((arr1, arr2))
print(r_arr)
print()

# --- where(): find the indices where a condition is true ---
arr = np.array([2, 4, 6, 8, 6, 3, 6])
res = np.where(arr == 6)
print(res)

res_g = np.where(arr % 2 == 0)  # indices of even numbers
print(res_g)

res_g = np.where(arr <= 5)  # indices of values <= 5
print(res_g)

# --- Sort: returns a new sorted array (does not change the original) ---
a = np.sort(arr)
print(a)

# --- Filter: select only elements matching a boolean condition ---
arr = np.array([32, 21, 34, 56, 12, 10])
fil_arr = arr > 20            # a boolean array: True where value > 20
new_arr = arr[fil_arr]        # keep only the elements where the filter is True
print(new_arr)
