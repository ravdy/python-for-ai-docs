[Course](../../README.md) / [Module 11](../README.md)

# 58 • Rank candidate passages

**8 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Generate document vectors](../../module-11/lecture-57/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Find the source for the query registry denied.

## 1. Understand the example

Our vectors contain zeros and ones. Multiplying corresponding values and adding them counts shared concepts. A vector database stores these representations and retrieves nearby records efficiently.

Local resources • [ops.py](ops.py) · [runbooks](runbooks). Keep these beside your script.

## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
from ops import retrieve
print(retrieve("volume full")[0])
```

Focus on line 2. The expression or statement to investigate is `retrieve("volume full")[0]`.

```bash
python example.py
```

Expected output on the reference setup

```text
disk.md
```



## 3. Your turn

Find the source for the query registry denied. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
image.md
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
from ops import retrieve
print(retrieve("registry denied")[0])
```

Test an unrelated question. The retriever rejects zero scores and tied best results.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>


### Extension

Follow the corresponding [package lab](../../projects/EXTENSIONS.md) to try the real library. The core example above runs entirely offline.

[Previous • Generate document vectors](../../module-11/lecture-57/README.md)

[Next • Assemble a grounded answer](../../module-11/lecture-59/README.md)
