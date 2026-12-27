"""Mini-Project 3: Automated CSV Report Cleaner (Pandas)."""

import logging
from pathlib import Path
import pandas as pd

logging.basicConfig(
    level=logging.INFO, format="%(levelname)s | %(message)s"
)


def clean_sales_csv(src: Path, dest: Path) -> pd.DataFrame:
    df = pd.read_csv(src)
    df = df.dropna(how="all")
    df["city"] = df["city"].astype(str).str.strip().str.title()
    prod = df["product"].astype(str).str.strip().str.title()
    df["product"] = prod
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
    df = df.dropna(subset=["amount"]).drop_duplicates()
    dest.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(dest, index=False)
    logging.info("Cleaned %s -> %d rows", src.name, len(df))
    return df


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[2]
    out = Path(__file__).parent / "sales_cleaned.csv"
    cleaned = clean_sales_csv(root / "data/sales_raw.csv", out)
    print(cleaned.to_string(index=False))
