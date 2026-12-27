from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    note = Path(tmp) / "notes.txt"

    # Write mode ("w")
    with note.open("w", encoding="utf-8") as f:
        f.write("Chai - Rs 15\n")
        f.write("Samosa - Rs 20\n")

    # Append mode ("a")
    with note.open("a", encoding="utf-8") as f:
        f.write("Jalebi - Rs 30\n")

    # Read back with with-statement (auto-closes!)
    with note.open("r", encoding="utf-8") as f:
        print(f.read().strip())
