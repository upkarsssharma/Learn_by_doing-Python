import json

raw = '{"city": "Indore", "temp": 27.5}'
obj = json.loads(raw)
print("City:", obj["city"], "| Temp:", obj["temp"])
