import sys

if sys.prefix != sys.base_prefix:
    print("Status: venv active hai")
else:
    print("Status: global Python chal raha hai")
