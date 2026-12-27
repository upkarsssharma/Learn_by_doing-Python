from pathlib import Path
import tempfile
import pandas as pd
import plotly.express as px

data = Path(__file__).resolve().parents[2] / "data"
df = pd.read_csv(data / "orders_analytics.csv")
df["net"] = df["qty"] * df["unit_price"]
agg = df.groupby(["city", "category"], as_index=False)["net"].sum()

fig = px.bar(
    agg, x="city", y="net", color="category", barmode="group",
    title="Interactive City Revenue by Category",
)
out = Path(tempfile.gettempdir()) / "ch51_plotly_bar.html"
fig.write_html(out, include_plotlyjs="cdn")
print("Saved Plotly HTML:", out.name, f"({out.stat().st_size} B)")
