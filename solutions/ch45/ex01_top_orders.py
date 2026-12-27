from pathlib import Path
import pandas as pd

data = Path(__file__).resolve().parents[2] / "data"
df = pd.read_csv(data / "orders_analytics.csv")
df["net"] = df["qty"] * df["unit_price"] * (
    1 - df["discount_pct"] / 100
)
print(df.nlargest(3, "net")[["order_id", "city", "net"]])
