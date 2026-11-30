import pandas as pd
import matplotlib.pyplot as plt

# Load Sales Dataset
df = pd.read_csv("Day-24/sales_data.csv")

# Display First 5 Records
print("\nSales Dataset:")
print(df.head())

# Display Dataset Information
print("\nDataset Information:")
print(df.info())


# Calculate Total Revenue
total_revenue = df["Revenue"].sum()
print("\nTotal Revenue:")
print(total_revenue)

# Calculate Total Profit
total_profit = df["Profit"].sum()
print("\nTotal Profit:")
print(total_profit)

# Calculate Total Orders
total_orders = df["Orders"].sum()
print("\nTotal Orders:")
print(total_orders)

# Find Highest Revenue Month
highest_revenue = df.loc[df["Revenue"].idxmax()]
print("\nHighest Revenue Month:")
print(highest_revenue[["Month", "Revenue"]])

# Find Lowest Revenue Month
lowest_revenue = df.loc[df["Revenue"].idxmin()]
print("\nLowest Revenue Month:")
print(lowest_revenue[["Month", "Revenue"]])

# Find Most Profitable Product Category
category_profit = df.groupby("Product Category")["Profit"].sum()
most_profitable_category = category_profit.idxmax()
print("\nProfit by Product Category:")
print(category_profit)
print("\nMost Profitable Category:")
print(most_profitable_category)

# Find Orders by Product Category
category_orders = df.groupby("Product Category")["Orders"].sum()
highest_order_category = category_orders.idxmax()
print("\nOrders by Product Category:")
print(category_orders)
print("\nHighest Order Count Category:")
print(highest_order_category)

# Line Chart - Monthly Revenue Trend
plt.figure(figsize=(12, 6))

plt.plot(
    df["Month"],
    df["Revenue"],
    marker="o",
    label="Monthly Revenue"
)
# Add Chart Title and Labels
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")

# Display Legend
plt.legend()

# Display Chart
plt.tight_layout()
plt.show()

# Bar Chart - Revenue by Product Category
category_revenue = df.groupby("Product Category")["Revenue"].sum()
plt.figure(figsize=(10, 6))
plt.bar(
    category_revenue.index,
    category_revenue.values,
    label="Total Revenue"
)
# Add Chart Title and Labels
plt.title("Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Revenue")

# Display Legend
plt.legend()

# Display Chart
plt.tight_layout()
plt.show()

# Pie Chart - Orders by Product Category
category_orders = df.groupby("Product Category")["Orders"].sum()
plt.figure(figsize=(8, 8))
plt.pie(
    category_orders,
    labels=category_orders.index,
    autopct="%1.1f%%",
    startangle=90
)
# Add Chart Title
plt.title("Orders by Product Category")

# Display Legend
plt.legend(title="Product Categories")

# Display Chart
plt.show()

# Bonus Chart - Revenue vs Profit Comparison
plt.figure(figsize=(12, 6))

plt.plot(
    df["Month"],
    df["Revenue"],
    marker="o",
    label="Revenue"
)
plt.plot(
    df["Month"],
    df["Profit"],
    marker="s",
    label="Profit"
)
# Add Chart Title and Labels
plt.title("Monthly Revenue vs Profit Comparison")
plt.xlabel("Month")
plt.ylabel("Amount")

# Display Legend
plt.legend()

# Display Chart
plt.tight_layout()
plt.show()