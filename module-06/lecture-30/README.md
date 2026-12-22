[Course](../../README.md) / [Module 6](../README.md)

# 30 • Import a local module

**8 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Describe a tool](../../module-06/lecture-29/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Use the imported helper to classify 95.

## 1. Understand the example

A module is a Python file. Open helpers.py beside the example. A from import brings one name into the script. Keep reusable logic separate from display code.

Local resources • [helpers.py](helpers.py). Keep these beside your script.

## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
from helpers import classify
print(classify(85))
```

Focus on line 2. The expression or statement to investigate is `classify(85)`.

```bash
python example.py
```

Expected output on the reference setup

```text
Warning
```



## 3. Your turn

Use the imported helper to classify 95. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
Critical
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
from helpers import classify
print(classify(95))
```

Change a threshold in helpers.py and rerun. Avoid naming your own file json.py.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Describe a tool](../../module-06/lecture-29/README.md)

[Next • Read and write a file](../../module-07/lecture-31/README.md)
