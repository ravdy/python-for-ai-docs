from pathlib import Path
folder = Path(__file__).resolve().parent
path = folder / "application.log"
print(path.is_file())
