[Course](../../README.md) / [Module 11](../README.md)

# 56 • Represent meaning numerically

**8 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Why supply a runbook](../../module-11/lecture-55/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Represent disk and timeout together.

## 1. Understand the example

An embedding represents text with numbers. Our teaching vector has three visible axes for network, storage and image errors. A learned model discovers associations from data. These handcrafted axes are deliberately limited.

Local resources • [ops.py](ops.py) · [runbooks](runbooks). Keep these beside your script.

## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
from ops import vector
print(vector("timeout"))
```

Focus on line 2. The expression or statement to investigate is `vector("timeout")`.

```bash
python example.py
```

Expected output on the reference setup

```text
[1, 0, 0]
```



## 3. Your turn

Represent disk and timeout together. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
[1, 1, 0]
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
from ops import vector
print(vector("disk timeout"))
```

Try volume and disk. Both share a manually chosen axis.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Why supply a runbook](../../module-11/lecture-55/README.md)

[Next • Generate document vectors](../../module-11/lecture-57/README.md)
