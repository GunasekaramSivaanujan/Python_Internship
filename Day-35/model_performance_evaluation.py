# Import Required Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)


# Load Student Score Dataset
df = pd.read_csv("Day-33/student_scores.csv")

# Display Dataset Information
print("STUDENT SCORE DATASET")
print(df.head())
print("\nTotal Records:", len(df))
print("Total Columns:", len(df.columns))

# Identify Features and Target
X = df[
    [
        "Study Hours",
        "Attendance",
        "Assignment Score",
        "Previous Score"
    ]
]

y = df["Exam Score"]

# Split Dataset into Training and Testing
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# Create Linear Regression Model
model = LinearRegression()


# Train the Model
model.fit(X_train, y_train)

# Generate Predictions
y_pred = model.predict(X_test)

# Calculate Residuals
residuals = y_test - y_pred

# Display Training Results
print("\nMODEL TRAINING RESULTS")
print("Training Records:", len(X_train))
print("Testing Records:", len(X_test))
print("\nLinear Regression Model Trained Successfully!")
print("Predictions Generated Successfully!")

# Calculate Evaluation Metrics
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

# Display Evaluation Metrics
print("\nMODEL PERFORMANCE METRICS")
print("MAE:", round(mae, 2))
print("MSE:", round(mse, 2))
print("RMSE:", round(rmse, 2))
print("R2 Score:", round(r2, 4))

# Actual vs Predicted Plot
plt.figure(figsize=(8, 5))
plt.scatter(
    y_test,
    y_pred,
    alpha=0.6,
    label="Predicted Scores"
)

# Ideal Prediction Line
plt.plot(
    [0, 100],
    [0, 100],
    linestyle="--",
    label="Ideal Prediction"
)

plt.xlabel("Actual Exam Score")
plt.ylabel("Predicted Exam Score")
plt.title("Actual vs Predicted Exam Scores")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

# Create Metric Comparison Table
metrics_table = pd.DataFrame({
    "Metric": ["MAE", "MSE", "RMSE", "R2 Score"],
    "Value": [mae, mse, rmse, r2]
})

# Display Metric Comparison Table
print("\nMODEL PERFORMANCE COMPARISON")
print(metrics_table.round(4))

# Model Performance Analysis

absolute_errors = np.abs(residuals)

average_error = absolute_errors.mean()

largest_error = absolute_errors.max()

# Identify Potential Large Errors

error_limit = (
    average_error + 2 * absolute_errors.std()
)

large_errors = absolute_errors[
    absolute_errors > error_limit
]


# Display Model Analysis
print("\nMODEL PERFORMANCE ANALYSIS")

# Question 1: Is the model performing well?
print("\n1. Model Performance:")
print("MAE:", round(mae, 2))
print("R2 Score:", round(r2, 4))

# Question 2: How large are typical errors?
print("\n2. Typical Prediction Error:")
print("Average Error:", round(average_error, 2))

# Question 3: Are there large outliers?
print("\n3. Large Prediction Errors:")
print("Largest Error:", round(largest_error, 2))
print("Potential Large Errors:", len(large_errors))

# Question 4: Does the model explain target variation?
print("\n4. Target Variation:")
print("R2 Score:", round(r2, 4))

# Question 5: What could improve the model?
print("\n5. Possible Improvements:")
print("- Use more relevant features.")
print("- Collect more quality data.")
print("- Investigate potential outliers.")
print("- Try other regression models.")

# BONUS TASK - Compare Two Models

# Model 1 - Using Two Features

X_train_1 = X_train[
    ["Study Hours", "Attendance"]
]

X_test_1 = X_test[
    ["Study Hours", "Attendance"]
]

model_1 = LinearRegression()
model_1.fit(X_train_1, y_train)
prediction_1 = model_1.predict(X_test_1)


# Model 2 - Using Four Features
model_2 = LinearRegression()
model_2.fit(X_train, y_train)
prediction_2 = model_2.predict(X_test)

# Calculate Model 1 Metrics
mae_1 = mean_absolute_error(y_test, prediction_1)
mse_1 = mean_squared_error(y_test, prediction_1)
rmse_1 = np.sqrt(mse_1)
r2_1 = r2_score(y_test, prediction_1)

# Calculate Model 2 Metrics
mae_2 = mean_absolute_error(y_test, prediction_2)
mse_2 = mean_squared_error(y_test, prediction_2)
rmse_2 = np.sqrt(mse_2)
r2_2 = r2_score(y_test, prediction_2)

# Create Model Comparison Table
model_comparison = pd.DataFrame({
    "Metric": ["MAE", "MSE", "RMSE", "R2 Score"],
    "Model 1 (2 Features)": [mae_1, mse_1, rmse_1, r2_1],
    "Model 2 (4 Features)": [mae_2, mse_2, rmse_2, r2_2]
})

# Display Comparison
print("\nTWO MODEL PERFORMANCE COMPARISON")
print(model_comparison.round(4))

# Residual Plot

residuals = y_test - y_pred

plt.figure(figsize=(8, 5))
plt.scatter(
    y_pred,
    residuals,
    alpha=0.6
)

# Zero Error Line
plt.axhline(
    y=0,
    linestyle="--",
    label="Zero Error Line"
)

plt.xlabel("Predicted Exam Score")
plt.ylabel("Residual (Actual - Predicted)")
plt.title("Residual Analysis")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()