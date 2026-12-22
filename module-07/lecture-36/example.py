import json
from pathlib import Path
config = json.loads(Path(__file__).with_name("config.yaml").read_text())
print(config["service"]["name"])
