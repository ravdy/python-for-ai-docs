[Course](../../README.md) / [Module 7](../README.md)

# 31 • Read and write a file

**8 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Import a local module](../../module-06/lecture-30/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Display the saved text in uppercase without changing the file.

## 1. Understand the example

A with block closes the file even on errors. Mode w replaces content. Mode a appends. This example writes only to a generated practice file.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
from pathlib import Path
path = Path(__file__).with_name("practice.txt")
with path.open("w", encoding="utf-8") as out:
    out.write("timeout")
print(path.read_text(encoding="utf-8"))
```

Focus on line 5. The expression or statement to investigate is `path.read_text(encoding="utf-8")`.

```bash
python example.py
```

Expected output on the reference setup

```text
timeout
```



## 3. Your turn

Display the saved text in uppercase without changing the file. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
TIMEOUT
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
from pathlib import Path
path = Path(__file__).with_name("practice.txt")
with path.open("w", encoding="utf-8") as out:
    out.write("timeout")
print(path.read_text(encoding="utf-8").upper())
```

Inspect practice.txt. Uppercase conversion happened in memory.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Import a local module](../../module-06/lecture-30/README.md)

[Next • Resolve file paths](../../module-07/lecture-32/README.md)
