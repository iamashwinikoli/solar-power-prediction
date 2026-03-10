import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("../data/solar_weather_dataset.csv")

# Convert timestamp to datetime
df["timestamp"] = pd.to_datetime(df["timestamp"])

# Extract hour
df["hour"] = df["timestamp"].dt.hour

# Cyclical features for hour
df["sin_hour"] = np.sin(2 * np.pi * df["hour"] / 24)
df["cos_hour"] = np.cos(2 * np.pi * df["hour"] / 24)

# Day of week
df["day_of_week"] = df["timestamp"].dt.dayofweek

# Weekend flag
df["is_weekend"] = df["day_of_week"].isin([5,6]).astype(int)

# Handle missing values
df.fillna(method="ffill", inplace=True)

# Save processed dataset
df.to_csv("../data/processed_solar_data.csv", index=False)

print("Data processing complete. File saved as processed_solar_data.csv")