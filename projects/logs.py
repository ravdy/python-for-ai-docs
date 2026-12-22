from ops import ROOT, errors
import json

lines = errors((ROOT / "application.log").read_text())
print(json.dumps(lines, indent=2))
