[Course](../../README.md) / [Module 7](../README.md)

# 33 • Project 2 • Filter logs

**9 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Resolve file paths](../../module-07/lecture-32/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Include WARNING lines too. Keep the original order.

## 1. Understand the example

splitlines removes newline boundaries. startswith checks the severity prefix so an INFO line that mentions ERROR is excluded.

Local resources • [application.log](application.log). Keep these beside your script.

## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
from pathlib import Path
lines = Path(__file__).with_name("application.log").read_text().splitlines()
for line in lines:
    if line.startswith("ERROR"):
        print(line)
```

Focus on line 4. The expression or statement to investigate is `line.startswith("ERROR")`.

```bash
python example.py
```

Expected output on the reference setup

```text
ERROR timeout
ERROR timeout
```



## 3. Your turn

Include WARNING lines too. Keep the original order. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
ERROR timeout
WARNING retry
ERROR timeout
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
from pathlib import Path
lines = Path(__file__).with_name("application.log").read_text().splitlines()
for line in lines:
    if line.startswith(("ERROR", "WARNING")):
        print(line)
```

Compare with a substring test. See projects/logs.py for duplicate removal and JSON export.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>


### Project workshop

Open the [project guide](../../projects/README.md) and run the matching milestone from the course root.

[Previous • Resolve file paths](../../module-07/lecture-32/README.md)

[Next • JSON text versus Python objects](../../module-07/lecture-34/README.md)
