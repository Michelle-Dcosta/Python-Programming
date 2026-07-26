"""
Day 3 - Tuples and Sets
------------------------
A tuple is like a list but immutable (cannot be changed after
creation) - written with parentheses. A set is an unordered
collection with no duplicate values, and supports mathematical
operations like union and intersection.
"""

# --- Tuple ---
# Note the trailing comma - without it, (3.14) would just be a float,
# not a tuple!
data = (3.14,)
print(type(data))
print()

# --- Sets ---
set_data = {1, 3, 64, 35}
print(set_data)
for i in set_data:
    print(i)
print()

# --- Set operations ---
a = {10, 20, 30, 40, 50}
b = {30, 40, 60, 70, 90}
print(a.intersection(b))  # elements common to both sets
print(a.union(b))         # all elements from both sets, no duplicates

# --- Using a set to remove duplicates from a list ---
list_data = [5, 6, 1, 1, 1, 3, 2]
list_data = set(list_data)
print(list(list_data))  # convert back to a list to use list methods like sort()
