[Course](../../README.md) / [Module 11](../README.md)

# 55 • Why supply a runbook

**6 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Project 3 • Analyze incidents](../../module-10/lecture-54/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Show the contents of disk.md using its filename.

## 1. Understand the example

A model cannot reliably know your private operational procedures. Retrieval supplies a relevant passage at question time and allows a reviewer to check it.

Local resources • [ops.py](ops.py) · [runbooks](runbooks). Keep these beside your script.

## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
from ops import documents
docs = documents()
print(sorted(docs))
```

Focus on line 3. The expression or statement to investigate is `sorted(docs)`.

```bash
python example.py
```

Expected output on the reference setup

```text
['disk.md', 'image.md', 'network.md']
```



## 3. Your turn

Show the contents of disk.md using its filename. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
For a full disk, inspect filesystem usage and large files.
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
from ops import documents
docs = documents()
print(docs["disk.md"])
```

Edit a copy of the runbook. Retrieval can expose the update without retraining.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Project 3 • Analyze incidents](../../module-10/lecture-54/README.md)

[Next • Represent meaning numerically](../../module-11/lecture-56/README.md)
