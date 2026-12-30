from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data/raw/SeoulBikeData.csv"
FIGURE_PATH = ROOT / "reports/figures/eda_overview.png"

df = pd.read_csv(DATA_PATH, encoding="latin1")

print(df.groupby("Functioning Day")["Rented Bike Count"].agg(["count", "mean", "max"]))

operating = df[df["Functioning Day"] == "Yes"].copy()
hourly = operating.groupby("Hour", as_index=False)["Rented Bike Count"].mean()

sns.set_theme(style="whitegrid")
fig, axes = plt.subplots(1, 3, figsize=(18, 5))

sns.histplot(data=operating, x="Rented Bike Count", bins=30, ax=axes[0])
axes[0].set_title("Rental Demand Distribution")

sns.lineplot(data=hourly, x="Hour", y="Rented Bike Count", marker="o", ax=axes[1])
axes[1].set_title("Average Demand by Hour")

sns.scatterplot(data=operating, x="Temperature(°C)", y="Rented Bike Count", alpha=0.25, ax=axes[2])
axes[2].set_title("Temperature vs Rental Demand")

fig.tight_layout()
fig.savefig(FIGURE_PATH, dpi=150)
plt.close(fig)

print("Saved:", FIGURE_PATH)