from pathlib import Path
import pandas as pd

data = Path(__file__).resolve().parents[2] / "data"
df = pd.read_csv(data / "orders_analytics.csv")
df["net"] = df["qty"] * df["unit_price"]

piv = pd.pivot_table(
    df, values="net", index="city", columns="category",
    aggfunc="sum", fill_value=0,
)
print("Pivot Table:\n", piv)

long = piv.reset_index().melt(
    id_vars="city", var_name="category", value_name="sales"
)
print("\nMelted shape:", long.shape)
print("\nCrosstab:\n", pd.crosstab(df["city"], df["category"]))
