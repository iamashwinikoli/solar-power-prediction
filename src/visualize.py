import pandas as pd
import matplotlib.pyplot as plt

# Load historical data
hist = pd.read_csv("../data/processed_solar_data.csv")

# Load predictions
pred = pd.read_csv("../data/future_predictions.csv")

hist["timestamp"] = pd.to_datetime(hist["timestamp"])
pred["timestamp"] = pd.to_datetime(pred["timestamp"])

# Last 7 days historical
hist = hist.tail(168)

plt.figure(figsize=(12,6))

plt.plot(hist["timestamp"], hist["solar_output"], label="Historical Solar Output")

plt.plot(pred["timestamp"], pred["predicted_solar_output"], label="Predicted Solar Output")

plt.legend()

plt.xlabel("Time")
plt.ylabel("Solar Output")

plt.title("Solar Power Prediction")

plt.show()