import importlib.util

has_pkg = importlib.util.find_spec("mysql") is not None
found = has_pkg and (
    importlib.util.find_spec("mysql.connector") is not None
)
print("mysql.connector ready?:", found)
