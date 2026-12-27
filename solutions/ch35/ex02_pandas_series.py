import pandas as pd

s = pd.Series([15, 20, 40], index=["Chai", "Samosa", "Coffee"])
print(s.to_string())
print("Max item:", s.idxmax())
