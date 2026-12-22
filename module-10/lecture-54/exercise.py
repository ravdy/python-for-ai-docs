# TODO: Print the evidence count alongside its supporting filename using a pair.
# Replace the placeholder in the code below.
from ops import report
from pathlib import Path
text = Path(__file__).with_name("application.log").read_text()
result = report(text)
print(...)
