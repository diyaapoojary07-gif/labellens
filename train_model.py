import pandas as pd

data = pd.read_csv(r"C:\labellens\frontend\labellens_inventory.csv")

print("Dataset loaded successfully!")
print("Total records:", len(data))

print("\nColumn names:")
print(data.columns.tolist())

print("\nMissing values:")
print(data.isnull().sum())

print("\nDataset preview:")
print(data.head())
print(data.dtypes)
# Create stock status labels
data["stock_status"] = (
    data["qty"] <= data["minStock"]
).astype(int)

print("\nStock status distribution:")
print(data["stock_status"].value_counts())

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report

# Select input features
X = data[["qty", "minStock", "buy", "sell"]]

# Select target
y = data["stock_status"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)


# Create model
model = DecisionTreeClassifier(max_depth=3, random_state=42)

# Train model
model.fit(X_train, y_train)

# Make predictions
predictions = model.predict(X_test)

# Evaluate model
print("\nModel training completed!")
print("Accuracy:", accuracy_score(y_test, predictions))
print(classification_report(y_test, predictions))

import joblib

joblib.dump(model, "labellens_stock_model.pkl")

print("Model saved successfully!")