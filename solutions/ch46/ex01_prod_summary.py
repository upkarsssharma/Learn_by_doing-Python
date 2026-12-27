from pathlib import Path
import pandas as pd

data = Path(__file__).resolve().parents[2] / "data"
df = pd.read_csv(data / "orders_analytics.csv")
print(df.groupby("product")["qty"].sum().sort_values(
    ascending=False
))
