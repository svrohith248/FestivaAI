import pandas as pd
from sklearn.ensemble import RandomForestRegressor

# 🔹 Load dataset
df = pd.read_csv("data/pricing.csv")

# 🔹 Convert categorical data to numbers
df["category"] = df["category"].astype("category").cat.codes
df["event_type"] = df["event_type"].astype("category").cat.codes

# 🔹 Features (inputs)
X = df[["event_type", "guests", "category"]]

# 🔹 Target (output)
y = df["price"]

# 🔹 Train model
model = RandomForestRegressor()
model.fit(X, y)

# 🔹 Prediction function
def predict_price(event_type, guests, category):
    input_data = pd.DataFrame([[event_type, guests, category]],
                              columns=["event_type", "guests", "category"])
    prediction = model.predict(input_data)
    return int(prediction[0])