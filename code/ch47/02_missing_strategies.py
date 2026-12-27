import numpy as np
import pandas as pd

df = pd.DataFrame({
    "city": ["Gwalior", "Delhi", "Mumbai", "Indore"],
    "sales": [1200.0, np.nan, 1800.0, np.nan],
    "note": ["OK", None, "OK", "Late"],
})
print("Null counts:\n", df.isna().sum())

filled = df.assign(
    sales=df["sales"].fillna(df["sales"].median()),
    note=df["note"].fillna("Missing"),
)
print("\nFilled:\n", filled)
