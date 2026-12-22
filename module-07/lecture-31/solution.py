from pathlib import Path
path = Path(__file__).with_name("practice.txt")
with path.open("w", encoding="utf-8") as out:
    out.write("timeout")
print(path.read_text(encoding="utf-8").upper())
