import pandas as pd
from sklearn.model_selection import train_test_split

# Load House Price Dataset
df = pd.read_csv("Day-30/house_data.csv")

# Display Dataset
print("House Price Dataset:")
print(df.head())
print("\nTotal Records:", len(df))
print("Total Columns:", len(df.columns))

# Identify Features and Target
X = df[
    ["Area (sq.ft)", "Bedrooms", "Bathrooms", "Age"]
]

y = df["Price"]

# Display Features
print("\nInput Features (X):")
print(X.head())

# Display Target
print("\nTarget Variable (y):")
print(y.head())

# Number of Features
print("\nNumber of Features:", X.shape[1])
print("Target Column: Price")

# Split Dataset into Training and Testing
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Display Split Results
print("\n--- 80/20 Train-Test Split ---")
print("Total Records:", len(df))
print("Training Records:", len(X_train))
print("Testing Records:", len(X_test))
print("Number of Features:", X.shape[1])
print("Target Column: Price")

# Bonus - 70/30 Train-Test Split
X_train_70, X_test_30, y_train_70, y_test_30 = train_test_split(
    X,
    y,
    test_size=0.3,
    random_state=42
)

# Display 70/30 Results
print("\n--- 70/30 Train-Test Split ---")
print("Total Records:", len(df))
print("Training Records:", len(X_train_70))
print("Testing Records:", len(X_test_30))
print("Number of Features:", X.shape[1])
print("Target Column: Price")

# Final Dataset Preparation Summary
print("\n===== DATASET PREPARATION SUMMARY =====")
print("Original Dataset:", df.shape)
print("\n80/20 Split:")
print("Training Data:", X_train.shape)
print("Testing Data:", X_test.shape)
print("\n70/30 Split:")
print("Training Data:", X_train_70.shape)
print("Testing Data:", X_test_30.shape)
print("\nFeatures:", list(X.columns))
print("Target:", y.name)
print("\nDataset Preparation Completed Successfully!")