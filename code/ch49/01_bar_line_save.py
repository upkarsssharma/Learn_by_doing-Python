from pathlib import Path
import tempfile
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

data = Path(__file__).resolve().parents[2] / "data"
df = pd.read_csv(data / "orders_analytics.csv")
df["net"] = df["qty"] * df["unit_price"]
city_sales = df.groupby("city")["net"].sum().sort_values()

fig, ax = plt.subplots(figsize=(6.5, 3.8))
ax.barh(city_sales.index, city_sales.values, color="#1E5F9E")
ax.set_title("Total Sales by City (Rs)")
ax.set_xlabel("Revenue (Rs)")
ax.grid(axis="x", linestyle="--", alpha=0.4)
fig.tight_layout()

out = Path(tempfile.gettempdir()) / "ch49_city_bar.png"
fig.savefig(out, dpi=150)
plt.close(fig)
print("Saved chart:", out.name, f"({out.stat().st_size} bytes)")
