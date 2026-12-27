from pathlib import Path
import pandas as pd

data = Path(__file__).resolve().parents[2] / "data"
df = pd.read_csv(data / "orders_analytics.csv")
df["date"] = pd.to_datetime(df["date"])
df["net"] = df["qty"] * df["unit_price"]

daily = df.groupby("date")["net"].sum().sort_index()
roll3 = daily.rolling(3, min_periods=1).mean().round(1)
print("Daily vs 3-day rolling (last 4):")
print(pd.DataFrame({"daily": daily, "roll3": roll3}).tail(4))

# Weekly resample
weekly = daily.resample("W").sum()
print("\nWeekly totals:\n", weekly)
