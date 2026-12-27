import json
from pathlib import Path
import requests

ROOT = Path(__file__).resolve().parents[2]
SAMPLE = ROOT / "data/api_users_sample.json"


def fetch_users(live: bool = False) -> list[dict]:
    if not live:
        return json.loads(SAMPLE.read_text(encoding="utf-8"))
    url = "https://jsonplaceholder.typicode.com/users"
    try:
        resp = requests.get(url, timeout=5)
        resp.raise_for_status()
        return resp.json()
    except requests.RequestException as err:
        print("Live API unavailable, using sample:", err)
        return json.loads(SAMPLE.read_text(encoding="utf-8"))


users = fetch_users(live=False)
for u in users[:3]:
    print(f"#{u['id']} - {u['name']}")
