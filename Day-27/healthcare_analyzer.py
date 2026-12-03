# Import Required Libraries

import pandas as pd
import numpy as np


# Generate 1000 Patient Records

np.random.seed(42)

age = np.random.randint(18, 81, 1000)

gender = np.random.choice(
    ["Male", "Female"], 1000
)

bmi = np.round(
    np.random.normal(27, 5, 1000), 1
)

blood_pressure = np.random.randint(
    90, 181, 1000
)

glucose = np.random.randint(
    70, 201, 1000
)

cholesterol = np.random.randint(
    120, 301, 1000
)


# Generate Disease Status

risk_score = (
    (age >= 50).astype(int)
    + (bmi >= 30).astype(int)
    + (glucose >= 140).astype(int)
)

disease_status = np.where(
    risk_score >= 2, "Yes", "No"
)


# Create DataFrame

data = {
    "Age": age,
    "Gender": gender,
    "BMI": bmi,
    "Blood Pressure": blood_pressure,
    "Glucose": glucose,
    "Cholesterol": cholesterol,
    "Disease Status": disease_status
}

df = pd.DataFrame(data)


# Save Dataset

df.to_csv(
    "Day-27/healthcare_data.csv",
    index=False
)

print("Healthcare Dataset Created Successfully!")
print(df.head())

# Import Visualization Libraries
import seaborn as sns
import matplotlib.pyplot as plt

# Load Healthcare Dataset
df = pd.read_csv("Day-27/healthcare_data.csv")

# Display First 5 Records
print("\nHealthcare Dataset:")
print(df.head())

# Display Dataset Information
print("\nDataset Information:")
print(df.info())

# Display Total Patient Records
print("\nTotal Patient Records:")
print(len(df))

# Histogram - Patient Age Distribution
plt.figure(figsize=(10, 6))

sns.histplot(
    data=df,
    x="Age",
    bins=10,
    kde=True
)

# Add Chart Title and Labels
plt.title("Patient Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of Patients")

# Display Chart
plt.tight_layout()
plt.show()

# Count Plot - Disease Status
plt.figure(figsize=(8, 6))
sns.countplot(
    data=df,
    x="Disease Status"
)

# Add Chart Title and Labels
plt.title("Patient Disease Status")
plt.xlabel("Disease Status")
plt.ylabel("Number of Patients")

# Display Chart
plt.tight_layout()
plt.show()

# Box Plot - BMI by Disease Status
plt.figure(figsize=(10, 6))
sns.boxplot(
    data=df,
    x="Disease Status",
    y="BMI"
)
# Add Chart Title and Labels
plt.title("BMI by Disease Status")
plt.xlabel("Disease Status")
plt.ylabel("BMI")

# Display Chart
plt.tight_layout()
plt.show()

# Scatter Plot - Age vs Glucose
plt.figure(figsize=(10, 6))
sns.scatterplot(
    data=df,
    x="Age",
    y="Glucose",
    hue="Disease Status"
)
# Add Chart Title and Labels
plt.title("Age vs Glucose Level")
plt.xlabel("Age")
plt.ylabel("Glucose Level")

# Display Legend
plt.legend(title="Disease Status")

# Display Chart
plt.tight_layout()
plt.show()

# Count Plot - Gender vs Disease Status
plt.figure(figsize=(8, 6))
sns.countplot(
    data=df,
    x="Gender",
    hue="Disease Status"
)
# Add Chart Title and Labels
plt.title("Gender vs Disease Status")
plt.xlabel("Gender")
plt.ylabel("Number of Patients")

# Display Legend
plt.legend(title="Disease Status")

# Display Chart
plt.tight_layout()
plt.show()

# Analyze Patient Data

# 1. Find Age Group with More Patients

age_groups = pd.cut(
    df["Age"],
    bins=[18, 30, 40, 50, 60, 80]
)

age_group_counts = age_groups.value_counts().sort_index()
print("\nPatients by Age Group:")
print(age_group_counts)
print("\nAge Group with More Patients:")
print(age_group_counts.idxmax())

# 2. Compare BMI by Disease Status
bmi_comparison = df.groupby("Disease Status")["BMI"].mean()
print("\nAverage BMI by Disease Status:")
print(bmi_comparison)
print("\nGroup with Higher BMI:")
print(bmi_comparison.idxmax())

# Identify BMI Outliers

Q1 = df["BMI"].quantile(0.25)
Q3 = df["BMI"].quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

outliers = df[
    (df["BMI"] < lower_limit) |
    (df["BMI"] > upper_limit)
]

print("\nBMI Outliers:")
print(outliers[["Age", "BMI", "Disease Status"]])
print("\nTotal Number of BMI Outliers:")
print(len(outliers))

# Analyze Relationships Between Variables
correlation = df[
    ["Age", "BMI", "Blood Pressure", "Glucose", "Cholesterol"]
].corr()
print("\nHealthcare Data Correlation:")
print(correlation)