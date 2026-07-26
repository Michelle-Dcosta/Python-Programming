"""
Day 5 - Pandas: Series and DataFrame
----------------------------------------
Pandas is built for working with tabular (spreadsheet-like) data.
- A Series is a single labeled column of data.
- A DataFrame is a full table made of multiple columns/Series.

Requires: pip install pandas
"""

import pandas as pd

print(pd.__version__)

# --- A Series from a plain list (default integer index: 0, 1, 2, 3) ---
data = [1, 2, 3, 4]
series_data = pd.Series(data)
print(series_data)

# --- A Series with a custom index ---
data = [1, 2, 3, 4]
series_data = pd.Series(data, index=['a', 'b', 'c', 'd'])
print(series_data)

# --- A Series from a dictionary (keys automatically become the index) ---
data = {"name": "a", "age": 25, "usn": "12345", "college": "aiet"}
series_data = pd.Series(data)
print(series_data)

# --- A DataFrame: a table built from a dictionary of equal-length lists ---
data = {
    "Students": ["a", "b", "c"],
    "usn": ["12", "23", "34"]
}
dataframe_data = pd.DataFrame(data)
print(dataframe_data)

# --- Accessing rows with .loc[] ---
print(dataframe_data.loc[0])          # a single row, by its label/index
print(dataframe_data.loc[[0, 1]])     # multiple rows at once, e.g. .loc[[0, 1, 2]]
