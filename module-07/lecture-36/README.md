[Course](../../README.md) / [Module 7](../README.md)

# 36 • Load YAML configuration

**9 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Persist a report](../../module-07/lecture-35/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Read the nested port field.

## 1. Understand the example

YAML indentation nests fields. The bundled config uses JSON-compatible YAML so the standard library can read it offline. See the optional track for ordinary block YAML with PyYAML safe_load.

Local resources • [config.yaml](config.yaml). Keep these beside your script.

## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
import json
from pathlib import Path
config = json.loads(Path(__file__).with_name("config.yaml").read_text())
print(config["service"]["name"])
```

Focus on line 4. The expression or statement to investigate is `config["service"]["name"]`.

```bash
python example.py
```

Expected output on the reference setup

```text
api
```



## 3. Your turn

Read the nested port field. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
443
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
import json
from pathlib import Path
config = json.loads(Path(__file__).with_name("config.yaml").read_text())
print(config["service"]["port"])
```

Change 443 to 8443. Quoting the number changes its type.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>


### Extension

Follow the corresponding [package lab](../../projects/EXTENSIONS.md) to try the real library. The core example above runs entirely offline.

[Previous • Persist a report](../../module-07/lecture-35/README.md)

[Next • Choose a method](../../module-08/lecture-37/README.md)
