# Import Required Libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Load House Price Dataset
df = pd.read_csv("Day-30/house_data.csv")

# Display Dataset
print("HOUSE PRICE DATASET")
print(df.head())
print("\nTotal Records:", len(df))
print("Total Columns:", len(df.columns))

# Identify Features and Target
X = df[
    ["Area (sq.ft)", "Bedrooms", "Bathrooms", "Age"]
]

y = df["Price"]


# Split Dataset into Training and Testing
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Display Split Information
print("\nDATASET SPLIT")
print("Total Records:", len(df))
print("Training Records:", len(X_train))
print("Testing Records:", len(X_test))
print("Number of Features:", X.shape[1])
print("Target Column:", y.name)

# Create Linear Regression Model
model = LinearRegression()

# Train the Model
model.fit(X_train, y_train)

# Display Training Result
print("\nMODEL TRAINING")
print("Linear Regression Model Created Successfully!")
print("Model Training Completed Successfully!")

# Make Predictions on Test Data
y_pred = model.predict(X_test)

# Compare Actual and Predicted Prices
comparison = pd.DataFrame({
    "Actual Price": y_test.values,
    "Predicted Price": y_pred
})

# Display Prediction Results
print("\nACTUAL vs PREDICTED HOUSE PRICES")
print(comparison.head(10))

# Predict Prices for 5 New Houses
new_houses = pd.DataFrame({
    "Area (sq.ft)": [1800, 1500, 2200, 1200, 2000],
    "Bedrooms": [3, 2, 4, 2, 3],
    "Bathrooms": [2, 1, 3, 1, 2],
    "Age": [5, 10, 3, 15, 7]
})

# Make Predictions
new_predictions = model.predict(new_houses)

# Display New House Predictions
new_houses["Predicted Price"] = new_predictions
print("\nNEW HOUSE PRICE PREDICTIONS")
print(new_houses)

# Display Model Parameters
print("\nMODEL PARAMETERS")
print("\nCoefficients:")
for feature, coefficient in zip(X.columns, model.coef_):
    print(f"{feature}: {coefficient:.2f}")
print("\nIntercept:")
print(f"{model.intercept_:.2f}")


# Explain Model Learning
print("\nMODEL LEARNING EXPLANATION")
print("The Linear Regression model learned the relationship")
print("between house features and house prices using training data.")
print("It uses Area, Bedrooms, Bathrooms and Age")
print("to predict house prices.")