def valid(data):
    return data.get("severity") in ("High", "Low")

for item in ({"severity": "High"}, {"severity": "Maybe"}, {}):
    print(valid(item))
