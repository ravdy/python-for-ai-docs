from ops import report
from pathlib import Path
text = Path(__file__).with_name("application.log").read_text()
result = report(text)
print((len(result["evidence"]), result["source"]))
