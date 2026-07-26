"""
Day 2/3 - Lists
----------------
Lists are Python's flexible, ordered collections. They support
adding, inserting, and directly changing elements by index.
"""

# --- Basic list operations ---
data = [1, 2, 3, 4, 5]
data.append(6)       # add 6 to the end
data.insert(2, 25)    # insert 25 at index 2
data[2] = 'f'         # overwrite the element at index 2
print(data)
print()

# --- Looping through a list two ways ---
data = [2, 5, 8, 6, 12, 13, 16]
for i in range(len(data)):   # by index
    print(data[i])
for v in data:               # directly by value
    print(v)

# --- Splitting a list based on a condition ---
d1 = []
d2 = []
for v in data:
    if v % 4 == 0:
        d1.append(v)
    if v % 6 == 0:
        d2.append(v)
print(f"list of 4:{d1}  , list of 6:{d2}")
print()

# --- Leader numbers: a number is a "leader" if it's greater than
#     every number that comes after it. Scan from the right. ---
data = [8, 9, 3, 5, 2, 6]
u = len(data)
Leader_no = 0
print("Leader numbers are:")
for i in range(u - 1, -1, -1):
    if data[i] > Leader_no:
        Leader_no = data[i]
        print(Leader_no, end=" ")
print()

# --- Peak numbers: an element that is greater than both its neighbors ---
data = [7, 9, 6, 4, 8, 3, 5]
u = len(data)
print("Peak numbers are:")
if data[0] > data[1]:
    print(data[0], end=" ")
for i in range(1, u - 1, 1):
    if data[i - 1] < data[i] > data[i + 1]:
        print(data[i], end=" ")
if data[u - 1] > data[u - 2]:
    print(data[u - 1], end=" ")
print()

# --- Slicing: data[start:stop] gets a sub-list ---
data = [1, 2, 3, 4, 5, 6]
print(data[1:3])  # elements at index 1 and 2 (stop index is excluded)
