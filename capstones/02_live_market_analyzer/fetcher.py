"""Threaded fetcher for Capstone 2 with offline JSON fallback."""

import json
from pathlib import Path
import threading
import requests

ROOT = Path(__file__).resolve().parents[2]
SNAPSHOT = ROOT / "data/market_snapshot.json"


def load_snapshot() -> dict:
    return json.loads(SNAPSHOT.read_text(encoding="utf-8"))


def _fetch_one(
    symbol: str,
    results: list[dict],
    lock: threading.Lock,
    live: bool,
    fallback: dict,
) -> None:
    data = None
    if live:
        url = f"https://example.invalid/quote/{symbol}"
        try:
            resp = requests.get(url, timeout=3)
            resp.raise_for_status()
            data = resp.json()
        except requests.RequestException:
            data = None
    if data is None:
        info = fallback["symbols"][symbol]
        data = {"symbol": symbol, **info}
    with lock:
        results.append(data)


def fetch_quotes_threaded(
    symbols: list[str] | None = None, live: bool = False
) -> list[dict]:
    fallback = load_snapshot()
    chosen = symbols or list(fallback["symbols"].keys())
    results: list[dict] = []
    lock = threading.Lock()
    threads = [
        threading.Thread(
            target=_fetch_one,
            args=(sym, results, lock, live, fallback),
        )
        for sym in chosen
    ]
    for th in threads:
        th.start()
    for th in threads:
        th.join()
    return sorted(results, key=lambda r: r["symbol"])
