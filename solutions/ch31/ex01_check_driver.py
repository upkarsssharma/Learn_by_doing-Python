import importlib.util

found = importlib.util.find_spec("mysql.connector") is not None
print("mysql.connector ready?:", found)
