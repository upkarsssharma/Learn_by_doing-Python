from pathlib import Path
import tempfile
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

data = Path(__file__).resolve().parents[2] / "data"
df = pd.read_csv(data / "orders_analytics.csv")
df["net"] = df["qty"] * df["unit_price"]

sns.set_theme(style="whitegrid")
fig, ax = plt.subplots(figsize=(6.5, 3.6))
sns.boxplot(data=df, x="category", y="net", hue="category", ax=ax)
ax.set_title("Order Revenue Spread by Category")
fig.tight_layout()

out = Path(tempfile.gettempdir()) / "ch50_boxplot.png"
fig.savefig(out, dpi=150)
plt.close(fig)
print("Saved seaborn boxplot:", out.name, out.stat().st_size, "B")
