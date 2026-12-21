import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

print("House Price Prediction Project")
print("Libraries Imported Successfully!")

# CREATE HOUSE PRICE DATASET
np.random.seed(42)
records = 1000

data = {
    "Area": np.random.randint(600, 4000, records),
    "Bedrooms": np.random.randint(1, 6, records),
    "Bathrooms": np.random.randint(1, 5, records),
    "Floors": np.random.randint(1, 4, records),
    "Age": np.random.randint(0, 31, records),
    "Parking": np.random.randint(0, 4, records),
    "Distance": np.random.uniform(1, 30, records)
}

df = pd.DataFrame(data)

df["Price"] = (
    df["Area"] * 40000
    + df["Bedrooms"] * 1000000
    + df["Bathrooms"] * 750000
    + df["Parking"] * 500000
    - df["Age"] * 150000
    - df["Distance"] * 200000
    + np.random.normal(0, 3000000, records)
)

df["Price"] = df["Price"].clip(lower=5000000).round(2)

df.to_csv("Day-37/house_prices.csv", index=False)

print("\nHOUSE PRICE DATASET CREATED")
print("Total Records:", len(df))
print("Total Columns:", len(df.columns))

# TASK 1 - DATA LOADING
df = pd.read_csv("Day-37/house_prices.csv")

print("\n========== DATA LOADING ==========")
print("\nFirst 5 Records:")
print(df.head())
print("\nDataset Shape:")
print(df.shape)
print("\nColumn Names:")
print(df.columns.tolist())
print("\nData Types:")
print(df.dtypes)
print("\nTotal Records:", len(df))
print("Total Columns:", len(df.columns))

# TASK 2 - DATA CLEANING
print("\n========== DATA CLEANING ==========")

# 1. Check Missing Values
print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# 2. Check Duplicate Records
print("\nDuplicate Records:", df.duplicated().sum())

# 3. Remove Duplicates
df = df.drop_duplicates()

# 4. Handle Missing Values
for column in df.columns:
    if df[column].isnull().sum() > 0:
        df[column] = df[column].fillna(df[column].median())

# 5. Correct Data Types
numeric_columns = [
    "Area", "Bedrooms", "Bathrooms", "Floors",
    "Age", "Parking", "Distance", "Price"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Handle invalid numerical values
df = df.dropna(subset=numeric_columns)

# 6. Remove Invalid Values
df = df[
    (df["Area"] > 0) &
    (df["Bedrooms"] > 0) &
    (df["Bathrooms"] > 0) &
    (df["Floors"] > 0) &
    (df["Age"] >= 0) &
    (df["Parking"] >= 0) &
    (df["Distance"] >= 0) &
    (df["Price"] > 0)
]

# 7. Outlier Detection using IQR
Q1 = df["Price"].quantile(0.25)
Q3 = df["Price"].quantile(0.75)
IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

outliers = df[
    (df["Price"] < lower_limit) |
    (df["Price"] > upper_limit)
]
print("\nPossible Price Outliers:", len(outliers))

# Cleaning Summary
print("\nDATA CLEANING SUMMARY")
print("Remaining Records:", len(df))
print("Remaining Missing Values:", df.isnull().sum().sum())
print("Remaining Duplicates:", df.duplicated().sum())
print("\nChanges Made:")
print("- Duplicate records removed.")
print("- Missing values handled.")
print("- Incorrect numerical values converted.")
print("- Invalid records removed.")
print("- Possible price outliers identified.")

# TASK 3 - EXPLORATORY DATA ANALYSIS
print("\n========== EXPLORATORY DATA ANALYSIS ==========")

# 1. House Price Distribution
plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="Price", kde=True)
plt.title("House Price Distribution")
plt.xlabel("House Price (LKR)")
plt.tight_layout()
plt.savefig("Day-37/price_distribution.png")
plt.show()

# 2. Area vs Price
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="Area", y="Price")
plt.title("Area vs House Price")
plt.xlabel("Area (sq.ft)")
plt.ylabel("Price (LKR)")
plt.tight_layout()
plt.savefig("Day-37/area_vs_price.png")
plt.show()

# 3. Bedrooms vs Price
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="Bedrooms", y="Price")
plt.title("Bedrooms vs House Price")
plt.tight_layout()
plt.savefig("Day-37/bedrooms_vs_price.png")
plt.show()

# 4. Box Plot for Price
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, y="Price")
plt.title("House Price Outlier Analysis")
plt.tight_layout()
plt.savefig("Day-37/price_boxplot.png")
plt.show()

# 5. Correlation Heatmap
plt.figure(figsize=(9, 6))
correlation = df.corr()
sns.heatmap(correlation, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Feature Correlation Heatmap")
plt.tight_layout()
plt.savefig("Day-37/correlation_heatmap.png")
plt.show()

# 5 EDA INSIGHTS
print("\n========== EDA INSIGHTS ==========")

print("\n1. Area and Price:")
area_correlation = df["Area"].corr(df["Price"])
print("Correlation:", round(area_correlation, 3))

print("\n2. Bedrooms and Price:")
bedroom_avg = df.groupby("Bedrooms")["Price"].mean()
print(bedroom_avg)

print("\n3. House Price:")
print("Average Price:", round(df["Price"].mean(), 2))
print("Minimum Price:", round(df["Price"].min(), 2))
print("Maximum Price:", round(df["Price"].max(), 2))

print("\n4. Property Age and Price:")
age_correlation = df["Age"].corr(df["Price"])
print("Correlation:", round(age_correlation, 3))

print("\n5. Distance and Price:")
distance_correlation = df["Distance"].corr(df["Price"])
print("Correlation:", round(distance_correlation, 3))

# TASK 4 - PREPARE ML DATA
print("\n========== PREPARE ML DATA ==========")

# Select Features
X = df[[
    "Area",
    "Bedrooms",
    "Bathrooms",
    "Floors",
    "Age",
    "Parking",
    "Distance"
]]

# Select Target
y = df["Price"]

# Split Dataset (80% Training, 20% Testing)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("\nTraining Data Shape:", X_train.shape)
print("Testing Data Shape:", X_test.shape)
print("\nML Data Preparation Completed!")

# TASK 5 - TRAIN THE MODEL

print("\n========== MODEL TRAINING ==========")

# Create Linear Regression Model
model = LinearRegression()

# Train the Model
model.fit(X_train, y_train)

print("\nLinear Regression Model Trained Successfully!")

# Display Model Coefficients
print("\nModel Intercept:", model.intercept_)
print("\nModel Coefficients:")
print(model.coef_)

# TASK 6 - MAKE PREDICTIONS
print("\n========== HOUSE PRICE PREDICTIONS ==========")

# Predict Test Data
y_pred = model.predict(X_test)

# Create Actual vs Predicted Table
results = pd.DataFrame({
    "Actual Price": y_test.values,
    "Predicted Price": y_pred
})

results["Error"] = abs(
    results["Actual Price"] - results["Predicted Price"]
)

print("\nActual Price vs Predicted Price:")
print(results.head(10))

# Predict 5 New Houses
new_houses = pd.DataFrame({
    "Area": [1000, 1500, 2000, 2500, 3000],
    "Bedrooms": [2, 3, 3, 4, 5],
    "Bathrooms": [1, 2, 2, 3, 4],
    "Floors": [1, 1, 2, 2, 3],
    "Age": [5, 10, 3, 8, 2],
    "Parking": [1, 1, 2, 2, 3],
    "Distance": [5, 8, 10, 12, 15]
})

new_predictions = model.predict(new_houses)

new_houses["Predicted Price"] = new_predictions

print("\nPredictions for 5 New Houses:")
print(new_houses)

# TASK 7 - MODEL EVALUATION
print("\n========== MODEL EVALUATION ==========")

# Calculate Evaluation Metrics
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

print("\nMean Absolute Error (MAE):", round(mae, 2))
print("Mean Squared Error (MSE):", round(mse, 2))
print("Root Mean Squared Error (RMSE):", round(rmse, 2))
print("R2 Score:", round(r2, 4))

# Actual vs Predicted Plot
plt.figure(figsize=(8, 5))
plt.scatter(y_test, y_pred)
plt.xlabel("Actual Price")
plt.ylabel("Predicted Price")
plt.title("Actual vs Predicted House Prices")
plt.tight_layout()
plt.savefig("Day-37/actual_vs_predicted.png")
plt.show()

# Residual / Error Plot
residuals = y_test - y_pred

plt.figure(figsize=(8, 5))
plt.scatter(y_pred, residuals)
plt.axhline(y=0, color="red", linestyle="--")
plt.xlabel("Predicted Price")
plt.ylabel("Prediction Error")
plt.title("Residual Error Plot")
plt.tight_layout()
plt.savefig("Day-37/residual_plot.png")
plt.show()
print("\nModel Evaluation Completed!")

# TASK 8 - ERROR ANALYSIS

print("\n========== ERROR ANALYSIS ==========")

# Calculate Prediction Errors
results["Absolute Error"] = abs(
    results["Actual Price"] - results["Predicted Price"]
)

# 5 Largest Prediction Errors
print("\n5 Largest Prediction Errors:")
print(results.nlargest(5, "Absolute Error"))

# 5 Smallest Prediction Errors
print("\n5 Smallest Prediction Errors:")
print(results.nsmallest(5, "Absolute Error"))

# Identify Possible Outliers
print("\nPossible Extreme Errors:")
print(results[results["Absolute Error"] > results["Absolute Error"].quantile(0.95)])

# Answer Analysis Questions
print("\n========== ERROR ANALYSIS QUESTIONS ==========")
print("1. Which features cause higher prediction errors?")
print("Area, Bedrooms and other house features may influence prediction errors.")
print("\n2. Does the model perform well for all house types?")
print("The model may perform differently for different house types.")
print("\n3. Are there extreme errors?")
print("Extreme errors can be identified using the largest prediction errors.")
print("\n4. Is Linear Regression suitable?")
print("Linear Regression is suitable for identifying linear relationships.")
print("\n5. How can the model be improved?")
print("Use more data, better features and advanced machine learning models.")
print("\nError Analysis Completed!")

# TASK 9 - NEW HOUSE PRICE PREDICTION
print("\n========== NEW HOUSE PRICE PREDICTION ==========")

def predict_house_price(area, bedrooms, bathrooms, floors, age, parking, distance):

    new_house = pd.DataFrame({
        "Area": [area],
        "Bedrooms": [bedrooms],
        "Bathrooms": [bathrooms],
        "Floors": [floors],
        "Age": [age],
        "Parking": [parking],
        "Distance": [distance]
    })

    predicted_price = model.predict(new_house)

    return round(predicted_price[0], 2)


# Test the Prediction Function
price = predict_house_price(
    area=1800,
    bedrooms=3,
    bathrooms=2,
    floors=2,
    age=5,
    parking=1,
    distance=8
)

print("\nNew House Details:")
print("Area: 1800 sq.ft")
print("Bedrooms: 3")
print("Bathrooms: 2")
print("Floors: 2")
print("Age: 5 years")
print("Parking: 1")
print("Distance: 8 km")

print("\nPredicted House Price (LKR):", price)
print("\nNew House Prediction Completed!")