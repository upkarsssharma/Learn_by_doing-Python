from pathlib import Path
import pandas as pd

data = Path(__file__).resolve().parents[2] / "data"
df = pd.read_csv(data / "orders_analytics.csv")
df["net"] = df["qty"] * df["unit_price"]

mi = df.groupby(["city", "category"])["net"].sum()
print("MultiIndex sample:")
print(mi.loc["Delhi"])
print("\nUnstacked:\n", mi.unstack(fill_value=0).head(3))

# Memory tip: category dtype cuts strings
before = df["city"].memory_usage(deep=True)
after = df["city"].astype("category").memory_usage(deep=True)
print(f"\nMemory city col: {before}B -> {after}B")
