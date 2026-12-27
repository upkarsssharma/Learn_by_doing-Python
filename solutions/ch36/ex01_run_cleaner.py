from pathlib import Path
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
mp = ROOT / "mini_projects/03_csv_report_cleaner"
sys.path.insert(0, str(mp))
import clean_reports as cr

raw = ROOT / "data/sales_raw.csv"
with tempfile.TemporaryDirectory() as tmp:
    df = cr.clean_sales_csv(raw, Path(tmp) / "out.csv")
    print("Clean rows:", len(df), "| Total:", df["amount"].sum())
