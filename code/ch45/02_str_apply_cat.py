from pathlib import Path
import pandas as pd

data = Path(__file__).resolve().parents[2] / "data"
df = pd.read_csv(data / "orders_analytics.csv")

df["city_code"] = df["city"].str[:3].str.upper()
df["tier_tag"] = df["rating"].apply(
    lambda r: "Top" if r >= 4.7 else "Good"
)
df["category"] = df["category"].astype("category")
print(df[["city_code", "product", "tier_tag"]].head(5))
print("Category dtype:", df["category"].dtype)
