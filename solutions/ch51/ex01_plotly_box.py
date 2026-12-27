from pathlib import Path
import tempfile
import pandas as pd
import plotly.express as px

data = Path(__file__).resolve().parents[2] / "data"
df = pd.read_csv(data / "orders_analytics.csv")
fig = px.box(df, x="category", y="rating", color="category")
out = Path(tempfile.gettempdir()) / "ex51_box.html"
fig.write_html(out, include_plotlyjs="cdn")
print("Saved:", out.name, out.exists())
