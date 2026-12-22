# TODO: Display the number of recorded errors.
# Replace the placeholder in the code below.
import json
from pathlib import Path
path = Path(__file__).with_name("result.json")
path.write_text(json.dumps({"errors": ["timeout", "disk"]}, indent=2))
saved = json.loads(path.read_text())
print(...)
