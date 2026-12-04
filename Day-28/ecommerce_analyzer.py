import pandas as pd
import numpy as np

# Generate 5000 E-Commerce Transactions
np.random.seed(42)
categories = {
    "Electronics": ["Laptop", "Mobile", "Headphones"],
    "Clothing": ["Shirt", "Jeans", "Shoes"],
    "Food": ["Snacks", "Drinks", "Groceries"],
    "Furniture": ["Chair", "Table", "Sofa"]
}

cities = ["Colombo", "Jaffna", "Kandy", "Galle", "Negombo"]
customer_age = np.random.randint(18, 66, 5000)
gender = np.random.choice(
    ["Male", "Female"], 5000
)
category = np.random.choice(
    list(categories.keys()), 5000
)
product = [
    np.random.choice(categories[cat])
    for cat in category
]
price = np.random.randint(500, 50001, 5000)
quantity = np.random.randint(1, 6, 5000)
discount = np.random.randint(0, 31, 5000)
rating = np.round(
    np.random.uniform(1, 5, 5000), 1
)
city = np.random.choice(cities, 5000)

# Calculate Revenue
revenue = np.round(
    price * quantity * (1 - discount / 100), 2
)

# Create DataFrame
data = {
    "Customer Age": customer_age,
    "Gender": gender,
    "Product": product,
    "Category": category,
    "Price": price,
    "Quantity": quantity,
    "Revenue": revenue,
    "Discount": discount,
    "Rating": rating,
    "City": city
}
df = pd.DataFrame(data)

# Save Dataset
df.to_csv(
    "Day-28/ecommerce_data.csv",
    index=False
)
print("E-Commerce Dataset Created Successfully!")
print(df.head())

# Import Visualization Libraries
import seaborn as sns
import matplotlib.pyplot as plt

# Load E-Commerce Dataset
df = pd.read_csv("Day-28/ecommerce_data.csv")

# Display First 5 Records
print("\nE-Commerce Dataset:")
print(df.head())

# Display Dataset Information
print("\nDataset Information:")
print(df.info())

# Display Total Transactions
print("\nTotal Transactions:")
print(len(df))

# Distribution Plot - Revenue Distribution
plt.figure(figsize=(10, 6))
sns.histplot(
    data=df,
    x="Revenue",
    bins=30,
    kde=True
)

# Add Chart Title and Labels
plt.title("Revenue Distribution")
plt.xlabel("Revenue")
plt.ylabel("Frequency")

# Display Chart
plt.tight_layout()
plt.show()

# Bar Plot - Revenue by Product Category
plt.figure(figsize=(10, 6))
sns.barplot(
    data=df,
    x="Category",
    y="Revenue"
)

# Add Chart Title and Labels
plt.title("Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Average Revenue")

# Display Chart
plt.tight_layout()
plt.show()

# Box Plot - Revenue Distribution
plt.figure(figsize=(10, 6))
sns.boxplot(
    data=df,
    y="Revenue"
)

# Add Chart Title and Labels
plt.title("Revenue Distribution - Box Plot")
plt.ylabel("Revenue")

# Display Chart
plt.tight_layout()
plt.show()

# Histogram - Customer Age Distribution
plt.figure(figsize=(10, 6))
sns.histplot(
    data=df,
    x="Customer Age",
    bins=20,
    kde=True
)
# Add Chart Title and Labels
plt.title("Customer Age Distribution")
plt.xlabel("Customer Age")
plt.ylabel("Frequency")

# Display Chart
plt.tight_layout()
plt.show()

# Count Plot - Product Category Count
plt.figure(figsize=(10, 6))
sns.countplot(
    data=df,
    x="Category"
)

# Add Chart Title and Labels
plt.title("Product Category Count")
plt.xlabel("Product Category")
plt.ylabel("Number of Transactions")

# Display Chart
plt.tight_layout()
plt.show()

# Correlation Heatmap - Numerical Features
numeric_df = df[
    ["Customer Age", "Price", "Quantity", "Revenue", "Discount", "Rating"]
]

correlation = numeric_df.corr()

plt.figure(figsize=(10, 8))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)
plt.title("E-Commerce Correlation Heatmap")
plt.tight_layout()
plt.show()

# Pair Plot - Selected Numerical Features
pair_data = df[
    ["Price", "Quantity", "Revenue", "Rating"]
].sample(500, random_state=42)

sns.pairplot(
    pair_data,
    diag_kind="hist"
)

plt.suptitle("Pair Plot of E-Commerce Features", y=1.02)

plt.show()

# E-Commerce Business Insights
# Total Revenue
total_revenue = df["Revenue"].sum()
print("\n--- E-Commerce Business Insights ---")
print("\nTotal Revenue:")
print(round(total_revenue, 2))

# Highest Revenue Category
category_revenue = df.groupby("Category")["Revenue"].sum()
print("\nRevenue by Category:")
print(category_revenue)
print("\nHighest Revenue Category:")
print(category_revenue.idxmax())

# Average Customer Rating by Category
average_rating = df.groupby("Category")["Rating"].mean()
print("\nAverage Rating by Category:")
print(average_rating.round(2))

# Average Customer Age
print("\nAverage Customer Age:")
print(round(df["Customer Age"].mean(), 2))