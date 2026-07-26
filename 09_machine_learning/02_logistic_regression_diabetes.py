"""
Machine Learning - Logistic Regression: Diabetes Prediction
-----------------------------------------------------------------
Logistic Regression is used for CLASSIFICATION (predicting a category,
like "tested_positive" or "tested_negative"), unlike Linear Regression
which predicts a continuous number.

Requires: pip install pandas scikit-learn
Data file: ../data/diabetes.csv
"""

import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score

# --- Load and inspect the data ---
df = pd.read_csv("../data/diabetes.csv")
print(df.head())
print(df.tail())
print(df.describe())
print(df.info())

# --- Clean the data ---
print(df.isnull().sum())
df.dropna(inplace=True)
print(df.isnull().sum())
df.drop_duplicates(inplace=True)

# --- Split into input features (ind) and target/output (dep) ---
ind = df[['preg', 'insu', 'skin', 'mass']]
dep = df['class']

# --- Train the model ---
model = LogisticRegression()
model.fit(ind, dep)

# --- Predict for one example: 1 pregnancy, insulin 199, skin 34, mass 45 ---
sample = pd.DataFrame([[1, 199, 34, 45]], columns=['preg', 'insu', 'skin', 'mass'])
print(model.predict(sample))

# --- Interactive prediction (uncomment to try with your own input) ---
# p = int(input("enter the pregnancies:"))
# i = float(input("enter the insulin:"))
# s = int(input("enter the skinthickness:"))
# m = float(input("enter the mass:"))
# result = model.predict([[p, i, s, m]])
# print("Your result is:", result[0])

# --- Evaluate the model on the training data itself ---
print(model.score(ind, dep))  # overall accuracy score

res_pre = model.predict(ind)
accuracy = accuracy_score(res_pre, dep)
print(accuracy)

# --- Precision: of everything predicted as positive/negative, how
#     many were actually correct? ---
pre = precision_score(res_pre, dep, pos_label='tested_positive')
print("tested positive:", pre)
pre = precision_score(res_pre, dep, pos_label='tested_negative')
print("tested negative:", pre)
