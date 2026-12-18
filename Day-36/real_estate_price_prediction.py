import pandas as pd
import numpy as np

# Load Real Estate Dataset
df = pd.read_csv("Day-36/real_estate_data.csv")

# Display Dataset Information
print("REAL ESTATE DATASET")
print(df.head())
print("\nTotal Records:", len(df))
print("Total Columns:", len(df.columns))
print("\nDataset Information:")
print(df.info())

# DATA EXPLORATION
print("\nDATASET SHAPE:")
print(df.shape)
print("\nCOLUMN NAMES:")
print(df.columns.tolist())
print("\nDATA TYPES:")
print(df.dtypes)
print("\nMISSING VALUES:")
print(df.isnull().sum())
print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())
print("\nSTATISTICAL SUMMARY:")
print(df.describe())

# DATA CLEANING

# Remove Duplicate Records
df = df.drop_duplicates()

# Handle Missing Values
for column in df.columns:

    if df[column].dtype == "object":
        df[column] = df[column].fillna(df[column].mode()[0])

    else:
        df[column] = df[column].fillna(df[column].median())


# Display Cleaning Results
print("\nDATA CLEANING RESULTS")
print("Remaining Records:", len(df))
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())
print("\nDuplicate Records After Cleaning:")
print(df.duplicated().sum())

# FEATURE SELECTION

# Select Input Features

features = [
    "Area",
    "Bedrooms",
    "Bathrooms",
    "Floors",
    "Property Age",
    "Location",
    "Parking Spaces",
    "Distance to City",
    "Property Type"
]

target = "Price"

# Display Selected Features
print("\nFEATURE SELECTION")
print("Input Features:")
print(features)
print("\nTarget Variable:")
print(target)

# ENCODE CATEGORICAL FEATURES
df = pd.get_dummies(
    df,
    columns=["Location", "Property Type"],
    dtype=int
)


# Display Updated Dataset
print("\nENCODED DATASET")
print(df.head())
print("\nUpdated Columns:")
print(df.columns.tolist())

# X AND Y SEPARATION
X = df.drop("Price", axis=1)
y = df["Price"]


# Display Separation Results
print("\nX / Y SEPARATION")
print("Input Features Shape:", X.shape)
print("Target Variable Shape:", y.shape)
print("\nInput Features:")
print(X.head())
print("\nTarget Price:")
print(y.head())

# TRAIN TEST SPLIT
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Display Split Results
print("\nTRAIN TEST SPLIT")
print("Training Records:", len(X_train))
print("Testing Records:", len(X_test))
print("Total Records:", len(X))

# MODEL TRAINING
from sklearn.linear_model import LinearRegression

# Create Model
model = LinearRegression()

# Train Model
model.fit(X_train, y_train)

# Display Training Result
print("\nMODEL TRAINING")
print("Linear Regression Model Trained Successfully!")

# MODEL PREDICTION
y_pred = model.predict(X_test)

# Display Predictions
print("\nHOUSE PRICE PREDICTIONS")
comparison = pd.DataFrame({
    "Actual Price": y_test.values,
    "Predicted Price": y_pred
})
print(comparison.head(10))

# MODEL EVALUATION

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# Calculate Metrics
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

# Display Results
print("\nMODEL PERFORMANCE")
print("MAE:", round(mae, 2))
print("MSE:", round(mse, 2))
print("RMSE:", round(rmse, 2))
print("R2 Score:", round(r2, 4))

# ACTUAL VS PREDICTED PLOT
import matplotlib.pyplot as plt
plt.figure(figsize=(8, 5))
plt.scatter(y_test, y_pred, alpha=0.6)
plt.xlabel("Actual House Price")
plt.ylabel("Predicted House Price")
plt.title("Actual vs Predicted House Prices")
plt.plot(
    [y_test.min(), y_test.max()],
    [y_test.min(), y_test.max()],
    linestyle="--"
)

plt.grid(True)
plt.tight_layout()
plt.show()

# RESIDUAL DISTRIBUTION
import seaborn as sns
residuals = y_test - y_pred

plt.figure(figsize=(8, 5))
sns.histplot(residuals, kde=True)
plt.xlabel("Prediction Error")
plt.ylabel("Frequency")
plt.title("Residual Distribution")
plt.grid(True)
plt.tight_layout()
plt.show()

# FEATURE VS TARGET
plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=df,
    x="Area",
    y="Price"
)

plt.xlabel("Area (sq.ft)")
plt.ylabel("House Price")
plt.title("Area vs House Price")
plt.grid(True)
plt.tight_layout()
plt.show()

# PREDICTION ERRORS
errors = y_test - y_pred
plt.figure(figsize=(8, 5))
plt.scatter(
    range(len(errors)),
    errors,
    alpha=0.6
)

plt.axhline(y=0, linestyle="--")
plt.xlabel("Test Record")
plt.ylabel("Prediction Error")
plt.title("Prediction Errors")
plt.grid(True)
plt.tight_layout()
plt.show()

# ERROR ANALYSIS
error_analysis = pd.DataFrame({
    "Actual Price": y_test.values,
    "Predicted Price": y_pred,
    "Error": y_test.values - y_pred
})

error_analysis["Absolute Error"] = abs(error_analysis["Error"])


# 10 Largest Errors
largest_errors = error_analysis.sort_values(
    by="Absolute Error",
    ascending=False
).head(10)


# 10 Smallest Errors
smallest_errors = error_analysis.sort_values(
    by="Absolute Error",
    ascending=True
).head(10)


# Display Results
print("\n10 LARGEST PREDICTION ERRORS")
print(largest_errors)
print("\n10 SMALLEST PREDICTION ERRORS")
print(smallest_errors)

# PREDICT 10 NEW PROPERTIES
new_properties = X_test.head(10).copy()
new_predictions = model.predict(new_properties)
print("\n10 NEW PROPERTY PRICE PREDICTIONS")
for i, price in enumerate(new_predictions, start=1):
    print(f"Property {i} - Predicted Price: LKR {price:,.2f}")

    # FINAL MODEL REPORT
print("\n========== FINAL MODEL REPORT ==========")
print("\nDATASET INFORMATION")
print("Total Records:", len(df))
print("Total Features:", X.shape[1])
print("\nDATA SPLIT")
print("Training Records:", len(X_train))
print("Testing Records:", len(X_test))
print("\nMODEL PERFORMANCE")
print("MAE:", round(mae, 2))
print("MSE:", round(mse, 2))
print("RMSE:", round(rmse, 2))
print("R2 Score:", round(r2, 4))
print("\nERROR ANALYSIS")
print("Best Prediction Error:",
      round(error_analysis["Absolute Error"].min(), 2))

print("Worst Prediction Error:",
      round(error_analysis["Absolute Error"].max(), 2))

print("\nMODEL CONCLUSION")

if r2 >= 0.7:
    print("The model shows good prediction performance.")
elif r2 >= 0.5:
    print("The model shows moderate prediction performance.")
else:
    print("The model needs improvement.")

print("\nPOSSIBLE IMPROVEMENTS")
print("- Collect more quality data.")
print("- Add relevant property features.")
print("- Try different regression algorithms.")

print("\n========== REPORT COMPLETED ==========")

# FEATURE DISTRIBUTIONS
numeric_features = [
    "Area",
    "Bedrooms",
    "Bathrooms",
    "Floors",
    "Property Age",
    "Parking Spaces",
    "Distance to City"
]

df[numeric_features].hist(
    figsize=(12, 8),
    bins=20
)

plt.suptitle("Real Estate Feature Distributions")
plt.tight_layout()
plt.show()

# PRICE DISTRIBUTION
plt.figure(figsize=(8, 5))

sns.histplot(
    data=df,
    x="Price",
    bins=30,
    kde=True
)

plt.title("Real Estate Price Distribution")
plt.xlabel("House Price (LKR)")
plt.ylabel("Frequency")

plt.tight_layout()
plt.show()

# AREA VS PRICE
plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x="Area",
    y="Price"
)

plt.title("Area vs House Price")
plt.xlabel("Area (sq.ft)")
plt.ylabel("House Price (LKR)")

plt.tight_layout()
plt.show()

# BEDROOM VS PRICE
plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df,
    x="Bedrooms",
    y="Price"
)

plt.title("Bedroom vs House Price")
plt.xlabel("Number of Bedrooms")
plt.ylabel("House Price (LKR)")

plt.tight_layout()
plt.show()

# CORRELATION HEATMAP
plt.figure(figsize=(10, 7))

correlation = df.corr(numeric_only=True)

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Real Estate Feature Correlation")

plt.tight_layout()
plt.show()

# OUTLIER ANALYSIS
plt.figure(figsize=(12, 6))
sns.boxplot(
    data=df[
        [
            "Area",
            "Bedrooms",
            "Bathrooms",
            "Floors",
            "Property Age",
            "Parking Spaces",
            "Distance to City"
        ]
    ]
)

plt.title("Real Estate Feature Outlier Analysis")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# BONUS - FEATURE COMBINATION COMPARISON
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

# Model 1 - Selected Features
features_1 = ["Area", "Bedrooms", "Bathrooms"]
model_1 = LinearRegression()
model_1.fit(X_train[features_1], y_train)
pred_1 = model_1.predict(X_test[features_1])


# Model 2 - All Features
model_2 = LinearRegression()
model_2.fit(X_train, y_train)
pred_2 = model_2.predict(X_test)

# Compare Model
comparison = pd.DataFrame({
    "Model": ["Model 1", "Model 2"],
    "MAE": [
        mean_absolute_error(y_test, pred_1),
        mean_absolute_error(y_test, pred_2)
    ],
    "R2 Score": [
        r2_score(y_test, pred_1),
        r2_score(y_test, pred_2)
    ]
})

print("\nFEATURE COMBINATION COMPARISON")
print(comparison.round(4))

# BONUS - TRAIN TEST SPLIT COMPARISON
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

# 70/30 Split
X_train_70, X_test_70, y_train_70, y_test_70 = train_test_split(
    X, y, test_size=0.3, random_state=42
)

model_70 = LinearRegression()
model_70.fit(X_train_70, y_train_70)
pred_70 = model_70.predict(X_test_70)

# 80/20 Split
X_train_80, X_test_80, y_train_80, y_test_80 = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model_80 = LinearRegression()
model_80.fit(X_train_80, y_train_80)
pred_80 = model_80.predict(X_test_80)

# Comparison Table
split_comparison = pd.DataFrame({
    "Split": ["70/30", "80/20"],
    "MAE": [
        mean_absolute_error(y_test_70, pred_70),
        mean_absolute_error(y_test_80, pred_80)
    ],
    "R2 Score": [
        r2_score(y_test_70, pred_70),
        r2_score(y_test_80, pred_80)
    ]
})

print("\nTRAIN TEST SPLIT COMPARISON")
print(split_comparison.round(4))

# BONUS - FEATURE SCALING

from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

# Create Scaled Model

scaled_model = make_pipeline(
    StandardScaler(),
    LinearRegression()
)

# Train Scaled Model
scaled_model.fit(X_train, y_train)

# Generate Predictions
scaled_predictions = scaled_model.predict(X_test)

# Compare Results
print("\nFEATURE SCALING COMPARISON")

print("Original Model MAE:",
      round(mean_absolute_error(y_test, y_pred), 2))

print("Scaled Model MAE:",
      round(mean_absolute_error(y_test, scaled_predictions), 2))

print("Original Model R2:",
      round(r2_score(y_test, y_pred), 4))

print("Scaled Model R2:",
      round(r2_score(y_test, scaled_predictions), 4))

# SAVE TRAINED MODEL
import joblib
import os

# Create Saved Model Folder
os.makedirs("Day-36/saved_model", exist_ok=True)

# Save Model
joblib.dump(
    model,
    "Day-36/saved_model/real_estate_model.pkl"
)

print("\nMODEL SAVED SUCCESSFULLY!")

print("Saved Location: Day-36/saved_model/real_estate_model.pkl")

# SIMPLE PROPERTY PREDICTION INTERFACE

print("\n===== REAL ESTATE PRICE PREDICTION =====")

area = float(input("Enter Area (sq.ft): "))
bedrooms = int(input("Enter Bedrooms: "))
bathrooms = int(input("Enter Bathrooms: "))
floors = int(input("Enter Floors: "))
property_age = int(input("Enter Property Age: "))
location = input("Enter Location: ")
parking = int(input("Enter Parking Spaces: "))
distance = float(input("Enter Distance to City: "))
property_type = input("Enter Property Type: ")


# Prepare User Input
new_data = pd.DataFrame([{
    "Area": area,
    "Bedrooms": bedrooms,
    "Bathrooms": bathrooms,
    "Floors": floors,
    "Property Age": property_age,
    "Parking Spaces": parking,
    "Distance to City": distance,
    "Location": location,
    "Property Type": property_type
}])


# Encode User Input
new_data = pd.get_dummies(
    new_data,
    columns=["Location", "Property Type"],
    dtype=int
)

new_data = new_data.reindex(
    columns=X.columns,
    fill_value=0
)

# Predict Price
predicted_price = model.predict(new_data)
print("\nEstimated House Price:")
print(f"LKR {predicted_price[0]:,.2f}")