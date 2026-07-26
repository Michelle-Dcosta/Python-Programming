"""
Day 4 - CSV Reading and Writing
---------------------------------
The built-in 'csv' module makes it easy to read and write comma
separated files without manually splitting strings on commas.
"""

import csv

# --- Reading a CSV row by row (each row becomes a list) ---
with open("../data/students.csv", "r", newline="") as file_handle:
    rows = csv.reader(file_handle)
    for d in rows:
        print(d)

# --- Reading only one column (index 1) from each row ---
with open("../data/students.csv", "r", newline="") as file_handle:
    rows = csv.reader(file_handle)
    for d in rows:
        print(d[1])

# --- DictReader: reads each row as a dictionary using the header row as keys ---
with open("../data/students.csv", "r", newline="") as file_handle:
    rows = csv.DictReader(file_handle)
    for d in rows:
        print(d['student_name'])

# --- Writing a new CSV file from a list of lists ---
data = [
    ['sl', 'product name', 'qty'],
    [1, 'iPhone', 25],
    [2, 'Samsung Galaxy', 30],
    [3, 'Nothing', 50]
]
with open("../data/products.csv", "w+", newline="") as fwh:
    writer = csv.writer(fwh)
    writer.writerows(data)

    # seek(0) rewinds back to the start of the file so we can read
    # what we just wrote, without closing and reopening it
    fwh.seek(0)
    r = csv.reader(fwh)
    for row in r:
        print(row)
print()
