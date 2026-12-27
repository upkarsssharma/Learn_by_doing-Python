from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    f = Path(tmp) / "hello.txt"
    f.write_text("Seekh rahe hain Python!\n", encoding="utf-8")
    print(f.read_text(encoding="utf-8").strip())
