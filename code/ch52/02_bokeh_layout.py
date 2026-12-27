from pathlib import Path
import tempfile
import pandas as pd
from bokeh.layouts import row
from bokeh.plotting import figure, output_file, save

data = Path(__file__).resolve().parents[2] / "data"
df = pd.read_csv(data / "orders_analytics.csv")

p1 = figure(width=300, height=260, title="Qty vs Price")
p1.scatter(df["qty"], df["unit_price"], size=8, color="#2E86C1")

p2 = figure(width=300, height=260, title="Qty vs Rating")
p2.scatter(df["qty"], df["rating"], size=8, color="#C87D1C")

out = Path(tempfile.gettempdir()) / "ch52_bokeh_layout.html"
output_file(str(out), title="Bokeh Side-by-Side")
save(row(p1, p2))
print("Saved Bokeh layout:", out.name, out.exists())
