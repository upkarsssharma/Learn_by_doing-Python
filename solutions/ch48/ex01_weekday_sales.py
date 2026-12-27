from pathlib import Path
import pandas as pd

data = Path(__file__).resolve().parents[2] / "data"
df = pd.read_csv(data / "orders_analytics.csv")
df["day"] = pd.to_datetime(df["date"]).dt.day_name()
print(df.groupby("day")["qty"].sum().head(4))
