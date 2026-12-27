import csv
from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    p = Path(tmp) / "sales.csv"
    with p.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["item", "qty", "price"])
        writer.writerow(["Chai", 10, 15])
        writer.writerow(["Samosa", 5, 20])

    with p.open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            tot = int(row["qty"]) * int(row["price"])
            print(row["item"], "->", tot)
