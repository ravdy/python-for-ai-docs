# TODO: Read the nested port field.
# Replace the placeholder in the code below.
import json
from pathlib import Path
config = json.loads(Path(__file__).with_name("config.yaml").read_text())
print(...)
