from pathlib import Path
import pandas as pd

root = Path(__file__).resolve().parents[2]
df = pd.read_csv(root / "data/sales_clean_demo.csv")
df["revenue"] = df["qty"] * df["price"]

filt = df[df["revenue"] >= 200]
big = filt.sort_values("revenue", ascending=False)
by_city = df.groupby("city")["revenue"].sum()

print("Top rows (rev >= 200):")
print(big[["city", "product", "revenue"]].to_string(index=False))
print("\nRevenue by city:")
print(by_city.to_string())
