from pathlib import Path
lines = Path(__file__).with_name("application.log").read_text().splitlines()
for line in lines:
    if line.startswith(("ERROR", "WARNING")):
        print(line)
