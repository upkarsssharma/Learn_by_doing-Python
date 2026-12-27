from pathlib import Path
import tempfile
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

data = Path(__file__).resolve().parents[2] / "data"
df = pd.read_csv(data / "orders_analytics.csv")
daily = df.groupby("date")["qty"].sum()

fig, ax = plt.subplots(figsize=(6.5, 3.2))
ax.plot(daily.index, daily.values, marker="o", color="#0E6251")
ax.set_title("Daily Qty Trend")
plt.xticks(rotation=35, fontsize=8)
fig.tight_layout()
out = Path(tempfile.gettempdir()) / "ex49_line.png"
fig.savefig(out, dpi=120)
plt.close(fig)
print("Saved:", out.name, out.exists())
