import json
raw = '{"severity":"High","cause":"unknown"}'
data = json.loads(raw)
print(data.get("severity") == "High" and data.get("cause") == "unknown")
