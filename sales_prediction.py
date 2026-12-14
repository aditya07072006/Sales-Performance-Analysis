"""
WEEK 4 - QUESTION 2: SALES PREDICTION USING REGRESSION
Dataset: Sample_data.xlsx (700 rows, 16 columns)
Algorithm: Random Forest Regressor

Run:
    python -m pip install pandas numpy matplotlib scikit-learn openpyxl
    python sales_prediction.py

Outputs:
    sales_predictions.csv
    actual_vs_predicted_sales.png
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# 1. Load the dataset
df = pd.read_excel("Sample_data.xlsx")

# 2. Select input features and target
target = "Sales"
numeric_features = [
    "Units Sold", "Manufacturing Price", "Sale Price",
    "Month Number", "Year"
]
categorical_features = [
    "Segment", "Country", "Product", "Discount Band", "Month Name"
]

numeric_features = [c for c in numeric_features if c in df.columns]
categorical_features = [c for c in categorical_features if c in df.columns]

X = df[numeric_features + categorical_features].copy()
y = pd.to_numeric(df[target], errors="coerce")

# Remove rows with missing target values
valid_rows = y.notna()
X = X.loc[valid_rows]
y = y.loc[valid_rows]

# 3. Preprocess numeric and categorical features
numeric_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median"))
])

categorical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

preprocessor = ColumnTransformer([
    ("num", numeric_pipeline, numeric_features),
    ("cat", categorical_pipeline, categorical_features)
])

# 4. Split into 80% training and 20% testing data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 5. Train the Random Forest Regression model
model = Pipeline([
    ("preprocessor", preprocessor),
    ("regressor", RandomForestRegressor(
        n_estimators=200, random_state=42, n_jobs=-1
    ))
])
model.fit(X_train, y_train)

# 6. Predict sales on test data
y_pred = model.predict(X_test)

# 7. Evaluate the model
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

print("SALES PREDICTION RESULTS")
print("------------------------")
print(f"Mean Absolute Error (MAE): {mae:,.2f}")
print(f"Mean Squared Error (MSE): {mse:,.2f}")
print(f"Root Mean Squared Error (RMSE): {rmse:,.2f}")
print(f"R2 Score: {r2:.4f}")

# 8. Save actual and predicted values
results = pd.DataFrame({
    "Actual Sales": y_test.to_numpy(),
    "Predicted Sales": y_pred.round(2),
    "Prediction Error": (y_test.to_numpy() - y_pred).round(2)
})
results.to_csv("sales_predictions.csv", index=False)

# 9. Plot actual vs predicted sales
plt.figure(figsize=(8, 6))
plt.scatter(y_test, y_pred, alpha=0.7)
limits = [
    min(float(y_test.min()), float(y_pred.min())),
    max(float(y_test.max()), float(y_pred.max()))
]
plt.plot(limits, limits, linestyle="--")
plt.xlabel("Actual Sales")
plt.ylabel("Predicted Sales")
plt.title("Actual vs Predicted Sales - Random Forest Regression")
plt.tight_layout()
plt.savefig("actual_vs_predicted_sales.png", dpi=160)
plt.show()

print("\nSaved: sales_predictions.csv")
print("Saved: actual_vs_predicted_sales.png")
