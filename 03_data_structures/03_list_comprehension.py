"""
Day 3 - List Comprehension
---------------------------
List comprehension is a compact way to build a list in a single line:
    [expression for item in iterable if condition]
It's equivalent to a for-loop that appends to a list, just shorter.
"""

# --- Even numbers from 2 to 10 ---
list_data = [i for i in range(2, 11, 2)]
print(list_data)

# --- Multiples of 3 from 1 to 15 ---
list_data = [i for i in range(1, 16) if i % 3 == 0]
print(list_data)

# --- Filter only uppercase letters from a mixed list of characters ---
list_data = ['a', 'A', 'c', 'C', 'D', 'd']
result_data = [ch for ch in list_data if ord(ch) >= ord('A') and ord(ch) <= ord('Z')]
print(result_data)
