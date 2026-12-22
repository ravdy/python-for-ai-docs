import json
from ops import report
data = report("ERROR registry denied")
print(json.dumps(data, indent=2))
