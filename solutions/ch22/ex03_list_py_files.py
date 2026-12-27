from pathlib import Path

files = sorted(p.name for p in Path(".").glob("*.py"))
print("Python files here:", len(files))
