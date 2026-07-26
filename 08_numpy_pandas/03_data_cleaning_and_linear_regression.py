"""
Day 5 - Data Cleaning + a First Machine Learning Model
----------------------------------------------------------
This example loads employee data, cleans it up (removing missing
values and duplicates, filtering outliers), then trains a simple
Linear Regression model to predict salary from years of experience.

Requires: pip install pandas scikit-learn
"""

import pandas as pd
from sklearn.linear_model import LinearRegression

# --- Load the raw data ---
df = pd.read_csv("../data/employees.csv")

# --- Data Cleaning ---
new_df = df.dropna()          # dropna() returns a NEW dataframe with missing rows removed
print(new_df)

df.dropna(inplace=True)       # inplace=True modifies df itself, instead of returning a copy
print(df)

df.drop_duplicates(inplace=True)  # remove exact duplicate rows
print(df)

# --- Drop rows on the basis of a condition (method 1: look at a column) ---
print(df['salary'])

# --- Drop rows on the basis of a condition (method 2: filter + drop by index) ---
df.drop(df[df["salary"] > 100000].index, inplace=True)  # remove high-salary outliers
df.sort_values(by='exp', ascending=False, inplace=True)  # sort by experience, highest first
print(df[["exp", "salary"]])

# To visualize the data, you could uncomment the following (requires matplotlib):
# import matplotlib.pyplot as plt
# df.plot(kind='scatter', x='exp', y='salary')
# plt.show()
print()

# --- Train a simple Linear Regression model: salary based on experience ---
X_train = df[["exp"]]
target = df["salary"]
model = LinearRegression()
model.fit(X_train, target)  # "Training" the model on our cleaned data

# Predict the salary for someone with 3.2 years of experience
predicted_salary = model.predict(pd.DataFrame([[3.2]], columns=["exp"]))
print(f"predicted salary: {predicted_salary[0]}")
print()
