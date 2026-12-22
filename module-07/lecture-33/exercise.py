# TODO: Include WARNING lines too. Keep the original order.
# Replace the placeholder in the code below.
from pathlib import Path
lines = Path(__file__).with_name("application.log").read_text().splitlines()
for line in lines:
    if ...:
        print(line)
