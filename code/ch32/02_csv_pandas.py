from pathlib import Path
import pandas as pd

root = Path(__file__).resolve().parents[2]
df = pd.read_csv(root / "data/sales_clean_demo.csv")
print(df.head(3).to_string(index=False))
print("Total rows:", len(df))
