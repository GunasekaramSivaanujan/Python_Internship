import pandas as pd
import numpy as np

# Generate 100 House Records
np.random.seed(42)
house_id = range(1, 101)
area = np.random.randint(500, 3001, 100)
bedrooms = np.random.randint(1, 6, 100)
bathrooms = np.random.randint(1, 4, 100)
age = np.random.randint(1, 31, 100)

# Calculate House Price
price = (
    area * 100
    + bedrooms * 10000
    + bathrooms * 5000
    - age * 1000
)

# Create DataFrame
data = {
    "House ID": house_id,
    "Area (sq.ft)": area,
    "Bedrooms": bedrooms,
    "Bathrooms": bathrooms,
    "Age": age,
    "Price": price
}
df = pd.DataFrame(data)

# Save Dataset
df.to_csv("Day-30/house_data.csv", index=False)
print("House Price Dataset Created Successfully!")
print(df.head())
print("Total Records:", len(df))

# Load House Price Dataset
df = pd.read_csv("Day-30/house_data.csv")

# Display First 5 Records
print("\nFirst 5 House Records:")
print(df.head())

# Display Dataset Shape
print("\nDataset Shape:")
print(df.shape)

# Display Dataset Information
print("\nDataset Information:")
print(df.info())

# Display Statistical Summary
print("\nStatistical Summary:")
print(df.describe())

# Area vs Price - Scatter Plot
import matplotlib.pyplot as plt
plt.figure(figsize=(10, 6))
plt.scatter(
    df["Area (sq.ft)"],
    df["Price"]
)

# Add Chart Title and Labels
plt.title("House Area vs House Price")
plt.xlabel("House Area (sq.ft)")
plt.ylabel("House Price")

# Display Chart
plt.tight_layout()
plt.show()

# Identify Linear Relationship
correlation = df["Area (sq.ft)"].corr(df["Price"])
print("\n--- Relationship Analysis ---")
print("Area vs Price Correlation:", round(correlation, 2))
if correlation > 0:
    print("Positive Relationship")

elif correlation < 0:
    print("Negative Relationship")

else:
    print("No Linear Relationship")

    # Identify Possible Outliers

plt.figure(figsize=(10, 5))

plt.boxplot(df["Price"])

plt.title("House Price - Outlier Detection")
plt.ylabel("House Price")

plt.tight_layout()
plt.show()

# Display Statistical Values
print("\n--- Outlier Analysis ---")

Q1 = df["Price"].quantile(0.25)
Q3 = df["Price"].quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

outliers = df[
    (df["Price"] < lower_limit) |
    (df["Price"] > upper_limit)
]
print("Possible Outliers:")
print(outliers)
print("Total Outliers:", len(outliers))

# Draw Approximate Regression Line
plt.figure(figsize=(10, 6))
plt.scatter(
    df["Area (sq.ft)"],
    df["Price"],
    label="Actual House Prices"
)

# Calculate Regression Line
m, c = np.polyfit(
    df["Area (sq.ft)"],
    df["Price"],
    1
)

predicted_price = (
    m * df["Area (sq.ft)"] + c
)

# Draw Regression Line
plt.plot(
    df["Area (sq.ft)"],
    predicted_price,
    color="red",
    label="Regression Line"
)

plt.title("House Area vs Price - Regression Line")
plt.xlabel("House Area (sq.ft)")
plt.ylabel("House Price")
plt.legend()
plt.tight_layout()
plt.show()

# Final House Price Analysis Report
print("\n===== HOUSE PRICE ANALYSIS REPORT =====")
print("\n1. Feature:")
print("Area (sq.ft)")
print("\n2. Target:")
print("Price")
print("\n3. Relationship:")
print("Positive Relationship")
print("\n4. Possible Outliers:")
print("Check the Box Plot and IQR results.")
print("\n5. Is Linear Regression Suitable?")
print("Yes, it can be suitable.")
print("\n6. Reason:")
print("House area and price have a positive linear relationship.")
print("A regression line can represent this relationship.")