import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib

# Load processed data
df = pd.read_csv("../data/processed_solar_data.csv")

# Features and target
features = [
    "temperature",
    "humidity",
    "cloud_cover",
    "wind_speed",
    "precipitation",
    "sin_hour",
    "cos_hour",
    "day_of_week",
    "is_weekend"
]

target = "solar_output"

X = df[features]
y = df[target]

# Chronological split
train_size = int(len(df) * 0.83)

X_train = X[:train_size]
X_val = X[train_size:]

y_train = y[:train_size]
y_val = y[train_size:]

# Train model
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Predictions
pred = model.predict(X_val)

# Metrics
mae = mean_absolute_error(y_val, pred)
rmse = np.sqrt(mean_squared_error(y_val, pred))
r2 = r2_score(y_val, pred)

print("MAE:", mae)
print("RMSE:", rmse)
print("R2:", r2)

# Save model
joblib.dump(model, "../model/solar_model.pkl")

print("Model saved in model/solar_model.pkl")