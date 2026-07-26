"""
Machine Learning - Practice: Real Estate Price Prediction
--------------------------------------------------------------
Predicts house price per unit area based on house age, distance to
the nearest MRT (metro) station, and number of nearby convenience
stores.

Requires: pip install pandas scikit-learn
Data file: ../data/real_estate.csv
"""

import pandas as pd
from sklearn.linear_model import LinearRegression

# --- Load and inspect the data ---
df = pd.read_csv("../data/real_estate.csv")
print(df.head())
print(df.tail())
print(df.describe())
print(df.info())

# --- Clean the data ---
print(df.isnull().sum())
df.drop_duplicates(inplace=True)

# --- Split into input features (ind) and target/output (dep) ---
ind = df[['X2 house age', 'X3 distance to the nearest MRT station', 'X4 number of convenience stores']]
dep = df['Y house price of unit area']

# --- Train the model ---
model = LinearRegression()
model.fit(ind, dep)

# --- Predict the price for a house: age 10, distance 1345m, 5 nearby stores ---
sample = pd.DataFrame([[10, 1345, 5]], columns=['X2 house age', 'X3 distance to the nearest MRT station', 'X4 number of convenience stores'])
print(model.predict(sample))

# --- R^2 score: how well the model fits the training data (closer to 1 is better) ---
print(model.score(ind, dep))
