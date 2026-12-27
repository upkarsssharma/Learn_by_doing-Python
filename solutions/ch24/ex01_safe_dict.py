data = {"a": 10}
try:
    print(data["missing"])
except KeyError as err:
    print("KeyError caught:", err)
