import json
from pathlib import Path
import tempfile

record = {
    "name": "Asha",
    "city": "Gwalior",
    "paid": True,
    "items": [1, 2],
}
text = json.dumps(record, indent=2)     # Python -> JSON str
back = json.loads(text)                 # JSON str -> dict

with tempfile.TemporaryDirectory() as tmp:
    jp = Path(tmp) / "rec.json"
    jp.write_text(text, encoding="utf-8")
    loaded = json.loads(jp.read_text(encoding="utf-8"))

print("City:", back["city"], "| Loaded paid:", loaded["paid"])
