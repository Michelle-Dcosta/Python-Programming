"""
Machine Learning - Linear Regression: Salary Prediction
-----------------------------------------------------------
Predicts a person's salary based on years of experience, age,
education level, and gender, using scikit-learn's LinearRegression.

Categorical columns (Education Level, Gender) are text, but ML models
need numbers - so we use LabelEncoder to convert each unique category
to a number (e.g. "Male" -> 1, "Female" -> 0).

Requires: pip install pandas scikit-learn
Data file: ../data/salary_data.csv
"""

import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import LabelEncoder

# --- Load and inspect the data ---
df = pd.read_csv("../data/salary_data.csv")
print(df.head())     # first 5 rows
print(df.tail())      # last 5 rows
print(df.describe())  # summary statistics (mean, min, max, etc.)
print(df.info())      # column names, data types, non-null counts

# --- Check for and remove missing values ---
print(df.isnull().sum())
df.dropna(inplace=True)
print(df.isnull().sum())  # should now all be 0

# --- Encode text categories as numbers ---
E_encoder = LabelEncoder()
df['Education_enc'] = E_encoder.fit_transform(df['Education Level'])
print(df.head())

G_encoder = LabelEncoder()
df['Gender_enc'] = G_encoder.fit_transform(df['Gender'])
print(df.head())

# --- Remove duplicate rows ---
df.drop_duplicates(inplace=True)
print(df.info())

# --- Split into input features (ind) and target/output (dep) ---
ind = df[['Years of Experience', 'Age', 'Education_enc', 'Gender_enc']]
dep = df['Salary']

# --- Train the model ---
model = LinearRegression()
model.fit(ind, dep)

# --- Predict salary for a specific example: 12 years experience, age 34,
#     Master's degree, Male ---
edu = E_encoder.transform(["Master's"])[0]
gen = G_encoder.transform(["Male"])[0]
sample = pd.DataFrame([[12, 34, edu, gen]], columns=['Years of Experience', 'Age', 'Education_enc', 'Gender_enc'])
print(model.predict(sample))

# --- Interactive prediction (uncomment to try with your own input) ---
# exp = float(input('Enter the years of experience:'))
# age = float(input('Enter the age:'))
# e = input('Enter the Education:')
# g = input('Enter the Gender:')
# ed = E_encoder.transform([e])[0]
# ge = G_encoder.transform([g])[0]
# result = model.predict([[exp, age, ed, ge]])
# print("the expected salary is:", result[0])
