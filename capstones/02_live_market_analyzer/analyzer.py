"""Vectorized Pandas/NumPy market analytics for Capstone 2."""

import numpy as np
import pandas as pd


def analyze_quotes(quotes: list[dict]) -> dict:
    df = pd.DataFrame(quotes)
    diff = df["close"] - df["open"]
    df["change"] = np.round(diff, 2)
    df["pct_change"] = np.round((diff / df["open"]) * 100, 2)
    df["status"] = np.where(df["change"] >= 0, "UP", "DOWN")
    ranked = df.sort_values("pct_change", ascending=False)
    by_sector = (
        df.groupby("sector")["pct_change"].mean().round(2).to_dict()
    )
    return {
        "table": ranked.reset_index(drop=True),
        "top_gainer": ranked.iloc[0]["symbol"],
        "top_loser": ranked.iloc[-1]["symbol"],
        "avg_pct": round(float(np.mean(df["pct_change"])), 2),
        "sector_avg_pct": by_sector,
    }
