[Course](../../README.md) / [Module 12](../README.md)

# 61 • Inspect function arguments

**8 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Choose a workflow or an agent](../../module-12/lecture-60/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Read host from the arguments dictionary.

## 1. Understand the example

Function calling separates proposing an action from executing it. The application reads the proposed tool name and validates arguments against a restricted schema.

Local resources • [ops.py](ops.py) · [runbooks](runbooks). Keep these beside your script.

## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
from ops import propose
call = propose("health db")
print(call["name"])
```

Focus on line 3. The expression or statement to investigate is `call["name"]`.

```bash
python example.py
```

Expected output on the reference setup

```text
health
```



## 3. Your turn

Read host from the arguments dictionary. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
db
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
from ops import propose
call = propose("health db")
print(call["arguments"]["host"])
```

Replace db with an unknown host. A proposal still needs authorization.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Choose a workflow or an agent](../../module-12/lecture-60/README.md)

[Next • Expose a read-only tool](../../module-12/lecture-62/README.md)
