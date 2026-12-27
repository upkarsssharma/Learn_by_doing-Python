from pathlib import Path
import tempfile
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

data = Path(__file__).resolve().parents[2] / "data"
df = pd.read_csv(data / "orders_analytics.csv")
fig, ax = plt.subplots(figsize=(6.0, 3.4))
sns.violinplot(data=df, x="category", y="rating", ax=ax)
ax.set_title("Rating Distribution by Category")
out = Path(tempfile.gettempdir()) / "ex50_violin.png"
fig.tight_layout()
fig.savefig(out, dpi=120)
plt.close(fig)
print("Saved:", out.name, out.exists())
