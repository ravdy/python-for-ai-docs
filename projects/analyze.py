from ops import ROOT, report
from pathlib import Path
import json
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("file", type=Path, nargs="?", default=ROOT / "application.log")
parser.add_argument("--host", choices=["api", "db"], default="api")
args = parser.parse_args()
print(json.dumps(report(args.file.read_text(encoding="utf-8"), args.host), indent=2))
