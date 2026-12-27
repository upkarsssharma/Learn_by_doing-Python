from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    f = Path(tmp) / "items.txt"
    f.write_text("aata\ndal\noil\nchai\n", encoding="utf-8")
    lines = f.read_text(encoding="utf-8").splitlines()
    print("Line count:", len(lines))
