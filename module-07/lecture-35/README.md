[Course](../../README.md) / [Module 7](../README.md)

# 35 • Persist a report

**8 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [JSON text versus Python objects](../../module-07/lecture-34/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Display the number of recorded errors.

## 1. Understand the example

Serialize structured data before writing. Indentation helps humans review a saved report. Reload it to confirm the round trip.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
import json
from pathlib import Path
path = Path(__file__).with_name("result.json")
path.write_text(json.dumps({"errors": ["timeout", "disk"]}, indent=2))
saved = json.loads(path.read_text())
print(saved["errors"])
```

Focus on line 6. The expression or statement to investigate is `saved["errors"]`.

```bash
python example.py
```

Expected output on the reference setup

```text
['timeout', 'disk']
```



## 3. Your turn

Display the number of recorded errors. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
2
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
import json
from pathlib import Path
path = Path(__file__).with_name("result.json")
path.write_text(json.dumps({"errors": ["timeout", "disk"]}, indent=2))
saved = json.loads(path.read_text())
print(len(saved["errors"]))
```

Open result.json. Count the list entries rather than the keys of the outer dictionary.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • JSON text versus Python objects](../../module-07/lecture-34/README.md)

[Next • Load YAML configuration](../../module-07/lecture-36/README.md)
