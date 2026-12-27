from pathlib import Path
import tempfile
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

data = Path(__file__).resolve().parents[2] / "data"
df = pd.read_csv(data / "orders_analytics.csv")

fig, axes = plt.subplots(1, 2, figsize=(7.5, 3.4))
axes[0].hist(df["qty"], bins=6, color="#2E86C1", edgecolor="white")
axes[0].set_title("Quantity Distribution")
axes[1].scatter(df["qty"], df["rating"], color="#C87D1C", s=45)
axes[1].set_title("Qty vs Rating")
axes[1].set_xlabel("Qty")
axes[1].set_ylabel("Rating")
fig.tight_layout()

out = Path(tempfile.gettempdir()) / "ch49_subplots.png"
fig.savefig(out, dpi=150)
plt.close(fig)
print("Saved subplots:", out.name, f"({out.stat().st_size} bytes)")
