# TODO: Display the saved text in uppercase without changing the file.
# Replace the placeholder in the code below.
from pathlib import Path
path = Path(__file__).with_name("practice.txt")
with path.open("w", encoding="utf-8") as out:
    out.write("timeout")
print(...)
