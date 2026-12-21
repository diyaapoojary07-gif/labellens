import joblib
import pandas as pd

# Load trained model
model = joblib.load("labellens_stock_model.pkl")

# New product details
new_product = pd.DataFrame([{
    "qty": 5,
    "minStock": 10,
    "buy": 30,
    "sell": 40
}])

# Predict stock status
prediction = model.predict(new_product)

if prediction[0] == 1:
    print("Low Stock - Restock Needed")
else:
    print("Sufficient Stock")