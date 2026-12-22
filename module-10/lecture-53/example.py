import json
raw = '{"severity":"High","cause":"unknown"}'
data = json.loads(raw)
print(data["cause"])
