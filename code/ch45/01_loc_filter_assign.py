from pathlib import Path
import pandas as pd

data = Path(__file__).resolve().parents[2] / "data"
df = pd.read_csv(data / "orders_analytics.csv")

# Net revenue via vectorized assign()
df = df.assign(
    gross=df["qty"] * df["unit_price"],
    net=lambda d: d["gross"] * (1 - d["discount_pct"] / 100),
)
mask = (df["city"].isin(["Delhi", "Mumbai"])) & (df["net"] >= 400)
top = df.loc[mask, ["order_id", "city", "product", "net"]]
print(top.to_string(index=False))
