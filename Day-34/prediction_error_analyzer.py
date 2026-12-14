# Import Required Libraries
import pandas as pd
import numpy as np

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error
)

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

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

# Create and Train Linear Regression Model
model = LinearRegression()
model.fit(X_train, y_train)

# Generate Predictions
y_pred = model.predict(X_test)

# Display Model Information
print("\nMODEL TRAINING RESULTS")
print("Training Records:", len(X_train))
print("Testing Records:", len(X_test))
print("\nModel Training Completed Successfully!")
print("Predictions Generated Successfully!")

# Create Prediction Analysis Table
comparison = pd.DataFrame({
    "Actual": y_test.values,
    "Predicted": y_pred
})

# Calculate Prediction Errors
comparison["Error"] = (
    comparison["Actual"] - comparison["Predicted"]
)

comparison["Absolute Error"] = abs(
    comparison["Error"]
)

comparison["Squared Error"] = (
    comparison["Error"] ** 2
)

# Display Prediction Analysis Table
print("\nPREDICTION ERROR ANALYSIS")
print(comparison.head(10))

# Calculate Evaluation Metrics
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)

# Display Evaluation Metrics
print("\nMODEL EVALUATION METRICS")
print("Mean Absolute Error (MAE):", round(mae, 2))
print("Mean Squared Error (MSE):", round(mse, 2))
print("Root Mean Squared Error (RMSE):", round(rmse, 2))

# Analyze Prediction Errors
average_error = comparison["Absolute Error"].mean()
largest_error = comparison["Absolute Error"].max()
smallest_error = comparison["Absolute Error"].min()

# Find Students with Largest and Smallest Errors
largest_error_student = comparison["Absolute Error"].idxmax()
smallest_error_student = comparison["Absolute Error"].idxmin()

# Display Error Analysis
print("\nPREDICTION ERROR ANALYSIS SUMMARY")
print("Average Error:", round(average_error, 2))
print("Largest Error:", round(largest_error, 2))
print("Smallest Error:", round(smallest_error, 2))
print("Student with Largest Error:", largest_error_student)
print("Student with Smallest Error:", smallest_error_student)

# Analyze the Impact of Large Errors
comparison = comparison.sort_values(
    by="Absolute Error",
    ascending=False
)

# Display Top 10 Largest Errors
print("\nTOP 10 LARGEST PREDICTION ERRORS")
print(comparison.head(10))

# Compare Error Contributions
total_squared_error = comparison["Squared Error"].sum()

top_10_squared_error = (
    comparison.head(10)["Squared Error"].sum()
)

contribution = (
    top_10_squared_error / total_squared_error
) * 100
print("\nLARGE ERROR IMPACT")
print("Total Squared Error:", round(total_squared_error, 2))
print("Top 10 Squared Error:", round(top_10_squared_error, 2))
print("Top 10 Contribution:", round(contribution, 2), "%")

# Create Second Linear Regression Model
model_2 = LinearRegression()
model_2.fit(X_train, y_train)

# Generate Second Model Predictions
y_pred_2 = model_2.predict(X_test)

# Calculate Second Model Evaluation Metrics
mae_2 = mean_absolute_error(y_test, y_pred_2)
mse_2 = mean_squared_error(y_test, y_pred_2)
rmse_2 = np.sqrt(mse_2)

# Compare Both Models
model_comparison = pd.DataFrame({
    "Metric": ["MAE", "MSE", "RMSE"],
    "Model 1": [mae, mse, rmse],
    "Model 2": [mae_2, mse_2, rmse_2]
})

# Display Model Comparison
print("\nMODEL COMPARISON")
print(model_comparison.round(2))

# Identify Better Model
if mae_2 < mae:
    print("\nModel 2 has lower MAE.")
elif mae_2 > mae:
    print("\nModel 1 has lower MAE.")
else:
    print("\nBoth models have equal MAE.")

    