"""Automated CSV, JSON & text report generator for Capstone 2."""

import json
import logging
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from analyzer import analyze_quotes
from fetcher import fetch_quotes_threaded

logger = logging.getLogger("market_reporter")


def generate_reports(out_dir: Path, live: bool = False) -> dict:
    quotes = fetch_quotes_threaded(live=live)
    stats = analyze_quotes(quotes)
    out_dir.mkdir(parents=True, exist_ok=True)

    csv_path = out_dir / "market_report.csv"
    stats["table"].to_csv(csv_path, index=False)

    summary = {
        "count": len(stats["table"]),
        "top_gainer": stats["top_gainer"],
        "top_loser": stats["top_loser"],
        "avg_pct": stats["avg_pct"],
        "sector_avg_pct": stats["sector_avg_pct"],
    }
    json_path = out_dir / "market_summary.json"
    jtxt = json.dumps(summary, indent=2)
    json_path.write_text(jtxt, encoding="utf-8")

    txt_lines = [
        "=== Market Data Summary ===",
        f"Symbols    : {summary['count']}",
        f"Top Gainer : {summary['top_gainer']}",
        f"Top Loser  : {summary['top_loser']}",
        f"Avg Change : {summary['avg_pct']}%",
    ]
    txt_path = out_dir / "market_summary.txt"
    txt_path.write_text("\n".join(txt_lines) + "\n", "utf-8")
    logger.info("Saved reports to %s", out_dir)
    return summary


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    out = HERE / "reports"
    res = generate_reports(out, live=False)
    print(json.dumps(res, indent=2))
