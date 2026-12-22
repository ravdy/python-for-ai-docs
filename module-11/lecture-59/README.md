[Course](../../README.md) / [Module 11](../README.md)

# 59 • Assemble a grounded answer

**10 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Rank candidate passages](../../module-11/lecture-58/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Use the query disk full and inspect its citation.

## 1. Understand the example

Retrieval-augmented generation combines the question with retrieved context before generation. Here a template quotes the matching check. The optional live sample sends that context to a model.

Local resources • [ops.py](ops.py) · [runbooks](runbooks). Keep these beside your script.

## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
from ops import retrieve
source, passage = retrieve("timeout")
print(source, passage)
```

Focus on line 2. The expression or statement to investigate is `"timeout"`.

```bash
python example.py
```

Expected output on the reference setup

```text
network.md For a timeout, check connectivity to the upstream service.
```



## 3. Your turn

Use the query disk full and inspect its citation. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
disk.md For a full disk, inspect filesystem usage and large files.
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
from ops import retrieve
source, passage = retrieve("disk full")
print(source, passage)
```

Ask about weather. The fallback should request more evidence. Never invent a reference.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>


### Extension

Follow the corresponding [package lab](../../projects/EXTENSIONS.md) to try the real library. The core example above runs entirely offline.

[Previous • Rank candidate passages](../../module-11/lecture-58/README.md)

[Next • Choose a workflow or an agent](../../module-12/lecture-60/README.md)
