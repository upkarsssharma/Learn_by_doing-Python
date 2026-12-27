from pathlib import Path
import tempfile
import pandas as pd
import plotly.express as px

data = Path(__file__).resolve().parents[2] / "data"
df = pd.read_csv(data / "orders_analytics.csv")
df["net"] = df["qty"] * df["unit_price"]

fig = px.scatter(
    df, x="qty", y="net", color="category", size="rating",
    hover_data=["city", "product"],
    title="Qty vs Revenue (Hover for City & Product)",
)
out = Path(tempfile.gettempdir()) / "ch51_plotly_scatter.html"
fig.write_html(out, include_plotlyjs="cdn")
print("Saved scatter:", out.name, "traces:", len(fig.data))
