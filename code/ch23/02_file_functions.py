from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    p = Path(tmp) / "demo.txt"
    p.write_text("Line1\nLine2\nLine3\n", encoding="utf-8")

    with p.open("r", encoding="utf-8") as f:
        print("First line:", f.readline().strip())
        print("Cursor pos:", f.tell())
        f.seek(0)
        print("All lines :", [ln.strip() for ln in f.readlines()])
