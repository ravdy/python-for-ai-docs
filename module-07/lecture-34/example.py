import json
raw = '{"ready": false, "error": null}'
data = json.loads(raw)
print(data["ready"])
