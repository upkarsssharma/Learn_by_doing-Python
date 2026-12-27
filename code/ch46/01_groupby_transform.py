from pathlib import Path
import pandas as pd

data = Path(__file__).resolve().parents[2] / "data"
df = pd.read_csv(data / "orders_analytics.csv")
df["net"] = df["qty"] * df["unit_price"] * (
    1 - df["discount_pct"] / 100
)

summary = df.groupby("city").agg(
    orders=("order_id", "count"),
    total_net=("net", "sum"),
    avg_rating=("rating", "mean"),
).round(2)
print(summary)

# Share of each order within its city
df["city_share"] = (
    df["net"] / df.groupby("city")["net"].transform("sum")
).round(3)
print("\nFirst 3 city shares:", df["city_share"].head(3).tolist())
