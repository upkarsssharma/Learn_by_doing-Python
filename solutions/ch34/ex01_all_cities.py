from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "mini_projects/02_weather_app"))
import weather_app as wa

for c in ("Gwalior", "Delhi", "Mumbai"):
    print(wa.format_report(c, wa.get_weather(c, live=False)))
