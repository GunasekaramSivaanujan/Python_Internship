# STUDENT PASS / FAIL PREDICTION
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

print("Student Pass/Fail Prediction Project")
print("Libraries Imported Successfully!")

# CREATE STUDENT DATASET
np.random.seed(42)

records = 500

data = {
    "Study_Hours": np.random.randint(1, 10, records),
    "Attendance": np.random.randint(40, 101, records),
    "Assignment_Score": np.random.randint(20, 101, records),
    "Previous_Score": np.random.randint(20, 101, records)
}

df = pd.DataFrame(data)

# Create Pass / Fail Target
df["Pass"] = (
    (df["Study_Hours"] >= 5) &
    (df["Attendance"] >= 60) &
    (df["Assignment_Score"] >= 50) &
    (df["Previous_Score"] >= 50)
).astype(int)

# Save Dataset
df.to_csv("Day-38/student_performance.csv", index=False)

print("\nSTUDENT DATASET CREATED")
print("Total Records:", len(df))
print("Total Columns:", len(df.columns))

# TASK 1 - LOAD THE DATASET
df = pd.read_csv("Day-38/student_performance.csv")

print("\n========== DATASET EXPLORATION ==========")

# Display First 5 Records
print("\nFirst 5 Student Records:")
print(df.head())

# Dataset Shape
print("\nDataset Shape:")
print(df.shape)

# Column Names
print("\nColumn Names:")
print(df.columns.tolist())

# Data Types
print("\nData Types:")
print(df.dtypes)

# Dataset Information
print("\nDataset Information:")
print(df.info())

# Pass / Fail Count
print("\nPass / Fail Count:")
print(df["Pass"].value_counts())

# TASK 2 - STUDY HOURS VS PASS/FAIL
plt.figure(figsize=(8, 5))

sns.barplot(data=df, x="Pass", y="Study_Hours")

plt.title("Study Hours vs Pass/Fail")
plt.xlabel("Pass (0 = Fail, 1 = Pass)")
plt.ylabel("Study Hours")

plt.tight_layout()
plt.show()

# TASK 3 - ATTENDANCE VS PASS/FAIL
plt.figure(figsize=(8, 5))

sns.barplot(data=df, x="Pass", y="Attendance")

plt.title("Attendance vs Pass/Fail")
plt.xlabel("Pass (0 = Fail, 1 = Pass)")
plt.ylabel("Attendance (%)")
plt.tight_layout()
plt.show()

# TASK 4 - FEATURES, TARGET AND CLASSES
print("\n========== FEATURES, TARGET AND CLASSES ==========")

# Features
X = df[[
    "Study_Hours",
    "Attendance",
    "Assignment_Score",
    "Previous_Score"
]]

# Target
y = df["Pass"]

# Classes
classes = df["Pass"].unique()

print("\nFeatures:")
print(X.columns.tolist())
print("\nTarget:")
print("Pass")
print("\nClasses:")
print("0 = Fail")
print("1 = Pass")
print("\nClassification Problem: Binary Classification")

# TASK 5 - WHY CLASSIFICATION?
print("\n========== WHY CLASSIFICATION? ==========")
print("1. The target variable is Pass.")
print("2. Pass has two possible values: 0 and 1.")
print("3. 0 represents Fail.")
print("4. 1 represents Pass.")
print("5. The model predicts categories, not numerical values.")
print("\nThis is a Binary Classification Problem.")

# BONUS TASK - RULE-BASED PREDICTION
print("\n========== RULE-BASED PREDICTION ==========")

def rule_based_prediction(study_hours, attendance,
                          assignment_score, previous_score):

    if (study_hours >= 5 and attendance >= 60
            and assignment_score >= 50
            and previous_score >= 50):
        return "Pass"
    else:
        return "Fail"


# Test Student
result = rule_based_prediction(7, 85, 75, 80)

print("\nStudent Details:")
print("Study Hours: 7")
print("Attendance: 85%")
print("Assignment Score: 75")
print("Previous Score: 80")
print("\nRule-Based Prediction:", result)

# BONUS TASK - LOGISTIC REGRESSION MODEL
print("\n========== LOGISTIC REGRESSION MODEL ==========")

# Split Dataset into Training and Testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Create Model
model = LogisticRegression(max_iter=1000)

# Train Model
model.fit(X_train, y_train)

# Make Predictions
y_pred = model.predict(X_test)

print("\nModel Trained Successfully!")

# Calculate Accuracy
accuracy = accuracy_score(y_test, y_pred)
print("Model Accuracy:", round(accuracy * 100, 2), "%")


# COMPARE BOTH PREDICTION METHODS
print("\n========== PREDICTION COMPARISON ==========")

# Test Student Details
study_hours = 7
attendance = 85
assignment_score = 75
previous_score = 80

# Rule-Based Prediction
rule_result = rule_based_prediction(
    study_hours,
    attendance,
    assignment_score,
    previous_score
)

# Logistic Regression Prediction
student = pd.DataFrame({
    "Study_Hours": [study_hours],
    "Attendance": [attendance],
    "Assignment_Score": [assignment_score],
    "Previous_Score": [previous_score]
})

ml_result = model.predict(student)[0]
ml_result = "Pass" if ml_result == 1 else "Fail"

print("\nRule-Based Prediction:", rule_result)
print("Logistic Regression Prediction:", ml_result)
print("\nComparison Completed!")

# MODEL EVALUATION
print("\n========== MODEL EVALUATION ==========")

# Confusion Matrix
cm = confusion_matrix(y_test, y_pred)

print("\nConfusion Matrix:")
print(cm)

# Classification Report
print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# Confusion Matrix Visualization
plt.figure(figsize=(6, 5))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=["Fail", "Pass"],
    yticklabels=["Fail", "Pass"]
)

plt.title("Student Pass/Fail Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.tight_layout()
plt.show()
print("\nModel Evaluation Completed!")