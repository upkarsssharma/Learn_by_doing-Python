"""Mini-Project 2: Weather App (Open-Meteo + offline JSON)."""

import json
from pathlib import Path
import requests

CITIES = {
    "Gwalior": (26.22, 78.18),
    "Delhi": (28.61, 77.21),
    "Mumbai": (19.08, 72.88),
}
ROOT = Path(__file__).resolve().parents[2]
OFFLINE = ROOT / "data/weather_sample.json"


def get_weather(city: str, live: bool = False) -> dict:
    city = city.strip().title()
    if city not in CITIES:
        raise ValueError(f"Supported cities: {', '.join(CITIES)}")
    if live:
        lat, lon = CITIES[city]
        fields = (
            "temperature_2m,relative_humidity_2m,wind_speed_10m"
        )
        url = (
            "https://api.open-meteo.com/v1/forecast"
            f"?latitude={lat}&longitude={lon}&current={fields}"
        )
        try:
            resp = requests.get(url, timeout=5)
            resp.raise_for_status()
            return resp.json()["current"]
        except requests.RequestException:
            print("Offline fallback use kar rahe hain...")
    sample = json.loads(OFFLINE.read_text(encoding="utf-8"))
    return sample[city]["current"]


def format_report(city: str, data: dict) -> str:
    return (
        f"{city.title()} Weather -> "
        f"Temp: {data['temperature_2m']} C | "
        f"Humidity: {data['relative_humidity_2m']}% | "
        f"Wind: {data['wind_speed_10m']} km/h"
    )


if __name__ == "__main__":
    city = input("City (Gwalior/Delhi/Mumbai): ")
    print(format_report(city, get_weather(city, live=False)))
