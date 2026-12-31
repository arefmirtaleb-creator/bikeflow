from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data/processed/bikeflow_clean.csv"

df = pd.read_csv(DATA_PATH, parse_dates=["timestamp"])
df = df.sort_values("timestamp").reset_index(drop=True)

n = len(df)
train_end = int(n * 0.70)
val_end = int(n * 0.85)

train = df.iloc[:train_end].copy()
val = df.iloc[train_end:val_end].copy()
test = df.iloc[val_end:].copy()

print("Train:", len(train), train["timestamp"].min(), train["timestamp"].max())
print("Validation:", len(val), val["timestamp"].min(), val["timestamp"].max())
print("Test:", len(test), test["timestamp"].min(), test["timestamp"].max())

train_mean = train["rented_bike_count"].mean()
y_val = val["rented_bike_count"].to_numpy()

predictions = np.full(len(y_val), train_mean)
errors = y_val - predictions

mae = np.mean(np.abs(errors))
rmse = np.sqrt(np.mean(errors ** 2))

print(f"Baseline prediction: {train_mean:.2f}")
print(f"Validation MAE: {mae:.2f}")
print(f"Validation RMSE: {rmse:.2f}")