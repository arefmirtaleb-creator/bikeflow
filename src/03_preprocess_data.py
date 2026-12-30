from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data/raw/SeoulBikeData.csv"
OUTPUT_PATH = ROOT / "data/processed/bikeflow_clean.csv"

df = pd.read_csv(DATA_PATH, encoding="latin1")

df = df.rename(columns={
    "Date": "date",
    "Rented Bike Count": "rented_bike_count",
    "Hour": "hour",
    "Temperature(°C)": "temperature",
    "Humidity(%)": "humidity",
    "Wind speed (m/s)": "wind_speed",
    "Visibility (10m)": "visibility",
    "Dew point temperature(°C)": "dew_point",
    "Solar Radiation (MJ/m2)": "solar_radiation",
    "Rainfall(mm)": "rainfall",
    "Snowfall (cm)": "snowfall",
    "Seasons": "season",
    "Holiday": "holiday",
    "Functioning Day": "functioning_day"
})

df = df[df["functioning_day"] == "Yes"].copy()

df["timestamp"] = pd.to_datetime(df["date"], format="%d/%m/%Y") + pd.to_timedelta(df["hour"], unit="h")

df["is_weekend"] = (df["timestamp"].dt.day_of_week >= 5).astype(int)
df["holiday"] = df["holiday"].map({"No Holiday": 0, "Holiday": 1})

df = df.drop(columns=["date", "functioning_day"])
df = df.sort_values("timestamp").reset_index(drop=True)

print("Shape:", df.shape)
print("Time range:", df["timestamp"].min(), df["timestamp"].max())
print("Missing values:", df.isna().sum().sum())
print("Duplicate timestamps:", df["timestamp"].duplicated().sum())
print(df.head())

df.to_csv(OUTPUT_PATH, index=False)
print("Saved:", OUTPUT_PATH)