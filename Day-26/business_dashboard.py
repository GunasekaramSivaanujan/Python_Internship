import pandas as pd
import matplotlib.pyplot as plt

# Load Business Dataset
df = pd.read_csv("Day-26/business_data.csv")

# Display First 5 Records
print("\nBusiness Dataset:")
print(df.head())

# Display Dataset Information
print("\nDataset Information:")
print(df.info())# Calculate Total Revenue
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

# Calculate Total Customers
total_customers = df["Customers"].sum()
print("\nTotal Customers:")
print(total_customers)

# Find Best Performing Month Based on Revenue
best_month = df.loc[df["Revenue"].idxmax()]
print("\nBest Performing Month:")
print(best_month[["Month", "Revenue"]])

# Find Lowest Revenue Month
lowest_month = df.loc[df["Revenue"].idxmin()]
print("\nLowest Revenue Month:")
print(lowest_month[["Month", "Revenue"]])

# Create Business KPI Dashboard
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Chart 1 - Revenue Trend
axes[0, 0].plot(
    df["Month"],
    df["Revenue"],
    marker="o",
    label="Revenue"
)
axes[0, 0].set_title("Monthly Revenue Trend")
axes[0, 0].set_xlabel("Month")
axes[0, 0].set_ylabel("Revenue")
axes[0, 0].legend()


# Chart 2 - Profit Trend
axes[0, 1].plot(
    df["Month"],
    df["Profit"],
    marker="o",
    label="Profit"
)
axes[0, 1].set_title("Monthly Profit Trend")
axes[0, 1].set_xlabel("Month")
axes[0, 1].set_ylabel("Profit")
axes[0, 1].legend()

# Chart 3 - Monthly Orders
axes[1, 0].bar(
    df["Month"],
    df["Orders"],
    label="Orders"
)
axes[1, 0].set_title("Monthly Orders")
axes[1, 0].set_xlabel("Month")
axes[1, 0].set_ylabel("Number of Orders")
axes[1, 0].legend()

# Chart 4 - Customer Growth
axes[1, 1].plot(
    df["Month"],
    df["Customers"],
    marker="o",
    label="Customers"
)
axes[1, 1].set_title("Monthly Customer Growth")
axes[1, 1].set_xlabel("Month")
axes[1, 1].set_ylabel("Number of Customers")
axes[1, 1].legend()

# Final Dashboard Layout
fig.suptitle(
    "Business KPI Dashboard",
    fontsize=18
)
# Rotate Month Labels
for ax in axes.flat:
    ax.tick_params(axis="x", rotation=45)

# Adjust Dashboard Spacing
plt.tight_layout(rect=[0, 0, 1, 0.96])

# Display Dashboard
plt.show()