[Course](../../README.md) / [Module 7](../README.md)

# 32 • Resolve file paths

**7 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Read and write a file](../../module-07/lecture-31/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Verify that the log exists as a regular file.

## 1. Understand the example

The working directory changes depending on where you run Python. __file__ identifies the script. Resolve its parent and join the data filename to make scripts portable.

Local resources • [application.log](application.log). Keep these beside your script.

## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
from pathlib import Path
folder = Path(__file__).resolve().parent
path = folder / "application.log"
print(path.name)
```

Focus on line 4. The expression or statement to investigate is `path.name`.

```bash
python example.py
```

Expected output on the reference setup

```text
application.log
```



## 3. Your turn

Verify that the log exists as a regular file. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
True
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
from pathlib import Path
folder = Path(__file__).resolve().parent
path = folder / "application.log"
print(path.is_file())
```

Run from another directory. A script-relative path should still work.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Read and write a file](../../module-07/lecture-31/README.md)

[Next • Project 2 • Filter logs](../../module-07/lecture-33/README.md)
