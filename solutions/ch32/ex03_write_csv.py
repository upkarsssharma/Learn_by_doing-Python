import csv
from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    p = Path(tmp) / "menu.csv"
    with p.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerows([["item", "rs"], ["Tea", 15], ["Coffee", 30]])
    print(p.read_text(encoding="utf-8").strip())
