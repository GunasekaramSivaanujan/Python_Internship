import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Generate 1000 Customer Records
np.random.seed(42)
data = {
    "Age": np.random.randint(18, 65, 1000),
    "Income": np.random.randint(20000, 150000, 1000),
    "Purchase Amount": np.random.randint(500, 20000, 1000),
    "Website Visits": np.random.randint(1, 50, 1000),
    "Time Spent": np.random.randint(1, 120, 1000),
    "Customer Rating": np.random.randint(1, 6, 1000)
}
df = pd.DataFrame(data)

# Save Dataset as CSV
df.to_csv("Day-25/customer_data.csv", index=False)
print("Customer dataset created successfully!")
print(df.head())

# Display First 5 Customer Records
print("\nFirst 5 Customer Records:")
print(df.head())

# Display Dataset Information
print("\nCustomer Dataset Information:")
print(df.info())

# Check Total Number of Customers
print("\nTotal Customer Records:")
print(len(df))

# Scatter Plot - Income vs Purchase Amount
plt.figure(figsize=(10, 6))

plt.scatter(
    df["Income"],
    df["Purchase Amount"],
    label="Customer Purchases"
)

# Add Chart Title and Labels
plt.title("Income vs Purchase Amount")
plt.xlabel("Income")
plt.ylabel("Purchase Amount")

# Display Legend
plt.legend()

# Display Chart
plt.tight_layout()
plt.show()

# Histogram - Customer Age Distribution
plt.figure(figsize=(10, 6))

plt.hist(
    df["Age"],
    bins=10,
    label="Customer Age"
)

# Add Chart Title and Labels
plt.title("Customer Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")

# Display Legend
plt.legend()

# Display Chart
plt.tight_layout()
plt.show()

# Histogram - Purchase Amount Distribution
plt.figure(figsize=(10, 6))
plt.hist(
    df["Purchase Amount"],
    bins=10,
    label="Purchase Amount"
)

# Add Chart Title and Labels
plt.title("Purchase Amount Distribution")
plt.xlabel("Purchase Amount")
plt.ylabel("Frequency")

# Display Legend
plt.legend()

# Display Chart
plt.tight_layout()
plt.show()

# Scatter Plot - Website Visits vs Purchase Amount
plt.figure(figsize=(10, 6))
plt.scatter(
    df["Website Visits"],
    df["Purchase Amount"],
    label="Customer Purchases"
)

# Add Chart Title and Labels
plt.title("Website Visits vs Purchase Amount")
plt.xlabel("Website Visits")
plt.ylabel("Purchase Amount")

# Display Legend
plt.legend()

# Display Chart
plt.tight_layout()
plt.show()

# Analyze Possible Relationships
print("\nCustomer Behavior Analysis:")
correlation = df[
    ["Income", "Purchase Amount", "Website Visits", "Time Spent"]
].corr()
print("\nPossible Relationships:")
print(correlation)

# Find Highest-Spending Customer Group
df["Age Group"] = pd.cut(
    df["Age"],
    bins=[18, 30, 40, 50, 65],
    labels=["18-30", "31-40", "41-50", "51-65"],
    include_lowest=True
)
age_group_spending = df.groupby(
    "Age Group",
    observed=False
)["Purchase Amount"].mean()
highest_spending_group = age_group_spending.idxmax()
print("\nAverage Purchase Amount by Age Group:")
print(age_group_spending)
print("\nHighest-Spending Customer Group:")
print(highest_spending_group)

# Identify Outliers in Purchase Amount
Q1 = df["Purchase Amount"].quantile(0.25)
Q3 = df["Purchase Amount"].quantile(0.75)
IQR = Q3 - Q1
lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR
outliers = df[
    (df["Purchase Amount"] < lower_limit) |
    (df["Purchase Amount"] > upper_limit)
]
print("\nPurchase Amount Outliers:")
print(outliers[["Age", "Income", "Purchase Amount"]])
print("\nTotal Number of Outliers:")
print(len(outliers))

# Analyze Customer Data Distribution
print("\nCustomer Data Distribution:")
print(
    df[
        ["Age", "Income", "Purchase Amount",
         "Website Visits", "Time Spent", "Customer Rating"]
    ].describe()
)

# Check Data Skewness
print("\nData Skewness:")
print(
    df[
        ["Age", "Income", "Purchase Amount",
         "Website Visits", "Time Spent"]
    ].skew()
)