[Course](../../README.md) / [Module 11](../README.md)

# 57 • Generate document vectors

**8 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Represent meaning numerically](../../module-11/lecture-56/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Retrieve the stored vector for image.md.

## 1. Understand the example

Apply the same encoder to the question and each document. Changing the encoder requires rebuilding the index. Open ops.py and inspect the synonym groups.

Local resources • [ops.py](ops.py) · [runbooks](runbooks). Keep these beside your script.

## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
from ops import documents, vector
index = {name: vector(body) for name, body in documents().items()}
print(index["disk.md"])
```

Focus on line 3. The expression or statement to investigate is `index["disk.md"]`.

```bash
python example.py
```

Expected output on the reference setup

```text
[0, 1, 0]
```



## 3. Your turn

Retrieve the stored vector for image.md. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
[0, 0, 1]
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
from ops import documents, vector
index = {name: vector(body) for name, body in documents().items()}
print(index["image.md"])
```

Try a question with no recognized words. A zero vector gives no evidence. The optional Chroma lab uses learned embeddings.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>


### Extension

Follow the corresponding [package lab](../../projects/EXTENSIONS.md) to try the real library. The core example above runs entirely offline.

[Previous • Represent meaning numerically](../../module-11/lecture-56/README.md)

[Next • Rank candidate passages](../../module-11/lecture-58/README.md)
