from pathlib import Path
import pandas as pd

data = Path(__file__).resolve().parents[2] / "data"
orders = pd.read_csv(data / "orders_analytics.csv")
dim = pd.read_csv(data / "customers_dim.csv")

merged = orders.merge(dim, on="city", how="left")
print("Merged cols:", list(merged.columns[-3:]))
print(merged.groupby("region")["qty"].sum())

# Concat top 2 and bottom 2 rows cleanly
mini = pd.concat(
    [orders.head(2), orders.tail(2)], ignore_index=True
)
print("\nConcat len:", len(mini))
