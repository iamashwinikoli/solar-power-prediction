import requests
import pandas as pd

# Replace with your real API key
API_KEY = "577eceb8bc9e6fde98982725d8b3e215"

# Pune location
lat = 18.52
lon = 73.86

url = f"https://api.openweathermap.org/data/2.5/forecast?lat={lat}&lon={lon}&appid={API_KEY}&units=metric"

try:
    response = requests.get(url)
    data = response.json()

    # Check if API returned correct data
    if "list" not in data:
        print("Error fetching weather data")
        print("API Response:", data)
        exit()

    rows = []

    for item in data["list"][:16]:   # next ~48 hours (3hr interval)

        rows.append({
            "timestamp": item.get("dt_txt"),
            "temperature": item.get("main", {}).get("temp"),
            "humidity": item.get("main", {}).get("humidity"),
            "cloud_cover": item.get("clouds", {}).get("all"),
            "wind_speed": item.get("wind", {}).get("speed"),
            "precipitation": item.get("rain", {}).get("3h", 0)
        })

    df = pd.DataFrame(rows)

    df.to_csv("../data/weather_forecast.csv", index=False)

    print("Weather forecast saved successfully!")
    print(df.head())

except Exception as e:
    print("Something went wrong:", e)