from pathlib import Path
import tempfile
import pandas as pd
from bokeh.models import ColumnDataSource, HoverTool
from bokeh.plotting import figure, output_file, save

data = Path(__file__).resolve().parents[2] / "data"
df = pd.read_csv(data / "orders_analytics.csv")
df["net"] = df["qty"] * df["unit_price"]
city_df = df.groupby("city", as_index=False)["net"].sum()

src = ColumnDataSource(city_df)
p = figure(
    x_range=city_df["city"].tolist(), height=320, width=560,
    title="Bokeh Interactive City Revenue",
)
p.vbar(x="city", top="net", width=0.6, source=src, color="#1E5F9E")
p.add_tools(HoverTool(tooltips=[("City", "@city"), ("Rs", "@net")]))

out = Path(tempfile.gettempdir()) / "ch52_bokeh_bar.html"
output_file(str(out), title="City Revenue")
save(p)
print("Saved Bokeh HTML:", out.name, f"({out.stat().st_size} B)")
