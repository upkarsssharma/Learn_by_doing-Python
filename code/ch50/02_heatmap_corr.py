from pathlib import Path
import tempfile
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

data = Path(__file__).resolve().parents[2] / "data"
df = pd.read_csv(data / "orders_analytics.csv")
corr = df[["qty", "unit_price", "discount_pct", "rating"]].corr()

fig, ax = plt.subplots(figsize=(5.2, 4.0))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="Blues", ax=ax)
ax.set_title("Feature Correlation Heatmap")
fig.tight_layout()

out = Path(tempfile.gettempdir()) / "ch50_heatmap.png"
fig.savefig(out, dpi=150)
plt.close(fig)
print("Saved heatmap:", out.name, "corr shape:", corr.shape)
