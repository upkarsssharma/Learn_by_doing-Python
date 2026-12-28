import os

port = int(os.environ.get("PORT", "8000"))
debug = os.environ.get("FLASK_DEBUG", "0") == "1"
print(f"Prod port={port} | debug={debug} (must be False in prod!)")
