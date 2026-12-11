# Import Required Libraries
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

# Generate 500 Student Records
np.random.seed(42)
students = 500
study_hours = np.random.uniform(1, 10, students)
attendance = np.random.uniform(50, 100, students)
assignment_score = np.random.uniform(40, 100, students)
previous_score = np.random.uniform(30, 100, students)

# Calculate Exam Scores
exam_score = (
    study_hours * 3
    + attendance * 0.2
    + assignment_score * 0.25
    + previous_score * 0.35
    + np.random.normal(0, 5, students)
)
exam_score = np.clip(exam_score, 0, 100)

# Create DataFrame
df = pd.DataFrame({
    "Study Hours": study_hours,
    "Attendance": attendance,
    "Assignment Score": assignment_score,
    "Previous Score": previous_score,
    "Exam Score": exam_score
})

# Save Dataset
df.to_csv("Day-33/student_scores.csv", index=False)

# Display Dataset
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

# Display Dataset Split Information
print("\nDATASET SPLIT")
print("Total Records:", len(df))
print("Training Records:", len(X_train))
print("Testing Records:", len(X_test))
print("Number of Features:", X.shape[1])
print("Target Column:", y.name)

# Create Linear Regression Model
model = LinearRegression()

# Train the Model
model.fit(X_train, y_train)

# Predict Exam Scores
y_pred = model.predict(X_test)

# Display Training Results
print("\nMODEL TRAINING RESULTS")
print("Model: Linear Regression")
print("Training Records:", len(X_train))
print("Testing Records:", len(X_test))
print("\nModel Training Completed Successfully!")
print("Exam Score Predictions Generated Successfully!")

# Compare Actual and Predicted Exam Scores
comparison = pd.DataFrame({
    "Actual Score": y_test.values,
    "Predicted Score": y_pred
})
comparison["Residual"] = (
    comparison["Actual Score"] - comparison["Predicted Score"]
)
comparison["Absolute Error"] = abs(comparison["Residual"])

# Display Comparison
print("\nACTUAL vs PREDICTED EXAM SCORES")
print(comparison.head(10))

# Actual vs Predicted Scatter Plot
plt.figure(figsize=(8, 5))
plt.scatter(
    comparison["Actual Score"],
    comparison["Predicted Score"],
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

# Identify Top 10 Largest Prediction Errors

top_errors = comparison.sort_values(
    by="Absolute Error",
    ascending=False
).head(10)


# Display Top 10 Errors
print("\nTOP 10 LARGEST PREDICTION ERRORS")
print(top_errors)


# Visualize Top 10 Errors
plt.figure(figsize=(10, 5))
plt.bar(
    range(1, 11),
    top_errors["Absolute Error"]
)

plt.xlabel("Student Rank")
plt.ylabel("Absolute Prediction Error")
plt.title("Top 10 Largest Prediction Errors")
plt.xticks(range(1, 11))
plt.grid(axis="y")
plt.tight_layout()
plt.show()

# Predict Exam Scores for 5 New Students 
new_students = pd.DataFrame({
    "Study Hours": [2, 4, 6, 8, 10],
    "Attendance": [60, 70, 80, 90, 95],
    "Assignment Score": [65, 70, 80, 85, 95],
    "Previous Score": [50, 60, 70, 80, 90]
})

# Generate Predictions
new_predictions = np.clip(
    model.predict(new_students),
    0,
    100
)

# Display Results
new_students["Predicted Exam Score"] = new_predictions
print("\nNEW STUDENT EXAM SCORE PREDICTIONS")
print(new_students)

