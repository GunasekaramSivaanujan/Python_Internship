# Import Pandas
import pandas as pd

# Dataset URL
url = "https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv"

# Load Dataset
df = pd.read_csv(url)

# Save Dataset
df.to_csv("Day-29/customer_churn.csv", index=False)
print("Customer Churn Dataset Downloaded Successfully!")
print(df.head())
print("Total Records:", len(df))

# Part 1 - Dataset Understanding
print("\n--- DATASET UNDERSTANDING ---")

# Display First 5 Records
print("\nFirst 5 Records:")
print(df.head())

# Number of Rows and Columns
print("\nDataset Shape:")
print(df.shape)

# Dataset Information
print("\nDataset Information:")
df.info()

# Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# Duplicate Records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Numerical Columns
print("\nNumerical Columns:")
print(df.select_dtypes(include="number").columns.tolist())

# Categorical Columns
print("\nCategorical Columns:")
print(df.select_dtypes(include="object").columns.tolist())

# Part 2 - Data Cleaning
print("\n--- DATA CLEANING ---")

# Convert TotalCharges to Numeric
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"],
    errors="coerce"
)

# Check Missing Values
print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# Remove Duplicate Records
df.drop_duplicates(inplace=True)

# Fill Missing Numerical Values
for column in df.select_dtypes(include="number").columns:
    df[column] = df[column].fillna(df[column].median())

# Check Missing Values After Cleaning
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())
print("\nDataset Shape After Cleaning:")
print(df.shape)

# Part 3 - Univariate Analysis
import matplotlib.pyplot as plt
import seaborn as sns

# Numerical Columns
numerical_columns = [
    "tenure",
    "MonthlyCharges",
    "TotalCharges"
]

# Create Distribution Plots
for column in numerical_columns:

    plt.figure(figsize=(8, 5))

    sns.histplot(
        data=df,
        x=column,
        kde=True,
        bins=30
    )
    plt.title(f"Distribution of {column}")
    plt.xlabel(column)
    plt.ylabel("Frequency")

    plt.tight_layout()
    plt.show()

    # Categorical Distribution Analysis
categorical_columns = [
    "gender",
    "Contract",
    "InternetService",
    "PaymentMethod",
    "Churn"
]

for column in categorical_columns:

    plt.figure(figsize=(9, 5))

    sns.countplot(
        data=df,
        x=column
    )
    plt.title(f"Distribution of {column}")
    plt.xlabel(column)
    plt.ylabel("Customer Count")

    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.show()

    # Part 4 - Bivariate Analysis
plt.figure(figsize=(9, 5))
sns.countplot(
    data=df,
    x="Contract",
    hue="Churn"
)

plt.title("Customer Churn by Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Customer Count")

plt.legend(title="Churn")

plt.tight_layout()
plt.show()

# Scatter Plot - Monthly Charges vs Tenure
plt.figure(figsize=(9, 5))

sns.scatterplot(
    data=df,
    x="tenure",
    y="MonthlyCharges",
    hue="Churn"
)

plt.title("Monthly Charges vs Customer Tenure")
plt.xlabel("Tenure (Months)")
plt.ylabel("Monthly Charges")
plt.legend(title="Churn")
plt.tight_layout()
plt.show()

# Part 5 - Multivariate Analysis
numerical_df = df[
    ["tenure", "MonthlyCharges", "TotalCharges"]
]

correlation = numerical_df.corr()

plt.figure(figsize=(8, 6))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)
plt.title("Customer Churn - Correlation Heatmap")
plt.tight_layout()
plt.show()

# Part 6 - Outlier Analysis
outlier_columns = [
    "tenure",
    "MonthlyCharges",
    "TotalCharges"
]

for column in outlier_columns:

    plt.figure(figsize=(8, 5))

    sns.boxplot(
        data=df,
        y=column
    )
    plt.title(f"Outlier Analysis - {column}")
    plt.ylabel(column)
    plt.tight_layout()
    plt.show()

    # Pair Plot - Customer Churn Features
pair_data = df[
    ["tenure", "MonthlyCharges", "TotalCharges"]
].sample(500, random_state=42)
sns.pairplot(
    pair_data,
    diag_kind="hist"
)
plt.suptitle(
    "Customer Churn - Pair Plot",
    y=1.02
)
plt.show()

# Line Plot - Customer Churn Trend

df["Churn_Status"] = df["Churn"].map({
    "Yes": 1,
    "No": 0
})

churn_trend = df.groupby("tenure")["Churn_Status"].mean() * 100

plt.figure(figsize=(10, 6))

sns.lineplot(
    x=churn_trend.index,
    y=churn_trend.values
)
plt.title("Customer Churn Rate by Tenure")
plt.xlabel("Customer Tenure (Months)")
plt.ylabel("Churn Rate (%)")
plt.tight_layout()
plt.show()

# Part 7 - Generate Business Insights
print("\n========== CUSTOMER CHURN INSIGHTS ==========")

# 1. Total Customers
print("1. Total Customers:", len(df))

# 2. Total Churned Customers
print("2. Churned Customers:", (df["Churn"] == "Yes").sum())

# 3. Overall Churn Rate
print("3. Overall Churn Rate:",
      round(df["Churn_Status"].mean() * 100, 2), "%")

# 4. Average Customer Tenure
print("4. Average Tenure:",
      round(df["tenure"].mean(), 2), "months")

# 5. Average Monthly Charges
print("5. Average Monthly Charges:",
      round(df["MonthlyCharges"].mean(), 2))

# 6. Average Total Charges
print("6. Average Total Charges:",
      round(df["TotalCharges"].mean(), 2))

# 7. Churn Rate by Gender
print("7. Churn Rate by Gender:")
print(df.groupby("gender")["Churn_Status"].mean() * 100)

# 8. Churn Rate by Contract
print("8. Churn Rate by Contract:")
print(df.groupby("Contract")["Churn_Status"].mean() * 100)

# 9. Churn Rate by Internet Service
print("9. Churn Rate by Internet Service:")
print(df.groupby("InternetService")["Churn_Status"].mean() * 100)

# 10. Churn Rate by Payment Method
print("10. Churn Rate by Payment Method:")
print(df.groupby("PaymentMethod")["Churn_Status"].mean() * 100)

# 11. Churn Rate by Senior Citizen
print("11. Churn Rate by Senior Citizen:")
print(df.groupby("SeniorCitizen")["Churn_Status"].mean() * 100)

# 12. Average Tenure by Churn
print("12. Average Tenure by Churn:")
print(df.groupby("Churn")["tenure"].mean())

# 13. Average Monthly Charges by Churn
print("13. Average Monthly Charges by Churn:")
print(df.groupby("Churn")["MonthlyCharges"].mean())

# 14. Churn Rate by Paperless Billing
print("14. Churn Rate by Paperless Billing:")
print(df.groupby("PaperlessBilling")["Churn_Status"].mean() * 100)

# 15. Churn Rate by Tech Support
print("15. Churn Rate by Tech Support:")
print(df.groupby("TechSupport")["Churn_Status"].mean() * 100)

# Part 8 - ML Preparation
print("\n========== ML PREPARATION ==========")

# Define Input Features (X)
X = df.drop(
    columns=["Churn", "Churn_Status", "customerID"]
)

# Define Target Variable (y)
y = df["Churn_Status"]

# Display Input Features
print("\nInput Features (X):")
print(X.head())

# Display Target Variable
print("\nTarget Variable (y):")
print(y.head())

# Display Shapes
print("\nX Shape:", X.shape)
print("y Shape:", y.shape)
print("\nML Preparation Completed Successfully!")

# Save Cleaned Dataset
df.to_csv(
    "Day-29/cleaned_customer_churn.csv",
    index=False
)
print("\nCleaned Dataset Saved Successfully!")

# Generate Final EDA Report
with open("Day-29/EDA_Report.txt", "w") as report:

    report.write("CUSTOMER CHURN - EDA REPORT\n")
    report.write("============================\n\n")

    report.write(f"Total Customers: {len(df)}\n")
    report.write(
        f"Total Churned Customers: {(df['Churn'] == 'Yes').sum()}\n"
    )
    report.write(
        f"Overall Churn Rate: {df['Churn_Status'].mean() * 100:.2f}%\n"
    )
    report.write(
        f"Average Tenure: {df['tenure'].mean():.2f} months\n"
    )
    report.write(
        f"Average Monthly Charges: {df['MonthlyCharges'].mean():.2f}\n"
    )
    report.write("\nCHURN RATE BY CONTRACT\n")
    report.write(
        df.groupby("Contract")["Churn_Status"].mean().to_string()
    )
    report.write("\n\nCHURN RATE BY INTERNET SERVICE\n")
    report.write(
        df.groupby("InternetService")["Churn_Status"].mean().to_string()
    )
print("\nEDA Report Generated Successfully!")