"""Capstone 2 Extend It (#1): ThreadPoolExecutor refactor on offline snapshot.

Data note: market_snapshot.json contains illustrative placeholder data only,
not live quotes or investment advice.
"""

from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path

DATA_PATH = (
    Path(__file__).resolve().parents[2] / "data" / "market_snapshot.json"
)


def pct_change(item: tuple[str, dict]) -> tuple[str, float]:
    sym, row = item
    open_p = row["open"]
    close_p = row["close"]
    return sym, round((close_p - open_p) / open_p * 100, 2)


def run_pool(max_workers: int = 4) -> list[tuple[str, float]]:
    raw = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    items = list(raw["symbols"].items())
    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        return sorted(
            pool.map(pct_change, items), key=lambda x: x[1], reverse=True
        )


if __name__ == "__main__":
    for sym, chg in run_pool():
        print(f"{sym:<10} {chg:+.2f}%")
