import pandas as pd
import numpy as np
import joblib

# Load model
model = joblib.load("../model/solar_model.pkl")

# Load weather forecast
df = pd.read_csv("../data/weather_forecast.csv")

# Convert timestamp
df["timestamp"] = pd.to_datetime(df["timestamp"])

# Feature engineering
df["hour"] = df["timestamp"].dt.hour
df["sin_hour"] = np.sin(2 * np.pi * df["hour"] / 24)
df["cos_hour"] = np.cos(2 * np.pi * df["hour"] / 24)
df["day_of_week"] = df["timestamp"].dt.dayofweek
df["is_weekend"] = df["day_of_week"].isin([5,6]).astype(int)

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

pred = model.predict(df[features])

pred = np.clip(pred, 0, None)

df["predicted_solar_output"] = pred

df.to_csv("../data/future_predictions.csv", index=False)

print(df[["timestamp","predicted_solar_output"]])