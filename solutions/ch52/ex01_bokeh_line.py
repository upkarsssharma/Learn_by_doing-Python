from pathlib import Path
import tempfile
import pandas as pd
from bokeh.plotting import figure, output_file, save

data = Path(__file__).resolve().parents[2] / "data"
df = pd.read_csv(data / "orders_analytics.csv")
daily = df.groupby("date", as_index=False)["qty"].sum()

p = figure(
    x_range=daily["date"].tolist(), width=540, height=280,
    title="Daily Qty (Bokeh)",
)
p.line(x=daily["date"], y=daily["qty"], line_width=2)
out = Path(tempfile.gettempdir()) / "ex52_line.html"
output_file(str(out))
save(p)
print("Saved:", out.name, out.exists())
