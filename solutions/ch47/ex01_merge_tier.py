from pathlib import Path
import pandas as pd

data = Path(__file__).resolve().parents[2] / "data"
orders = pd.read_csv(data / "orders_analytics.csv")
dim = pd.read_csv(data / "customers_dim.csv")
merged = orders.merge(dim, on="city", how="inner")
print(merged.groupby("tier")["qty"].sum())
