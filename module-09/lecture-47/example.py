def valid(data):
    return bool(data.get("severity"))

for item in ({"severity": "High"}, {"severity": "Maybe"}, {}):
    print(valid(item))
