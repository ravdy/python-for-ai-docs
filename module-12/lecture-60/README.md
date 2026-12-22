[Course](../../README.md) / [Module 12](../README.md)

# 60 • Choose a workflow or an agent

**7 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Assemble a grounded answer](../../module-11/lecture-59/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Request a health check for api using the exact words health api.

## 1. Understand the example

A workflow follows fixed steps. An agent chooses the next action using observations. Our local router simulates one choice with rules. The optional lab delegates that choice to an LLM.

Local resources • [ops.py](ops.py) · [runbooks](runbooks). Keep these beside your script.

## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
from ops import propose
print(propose("hello"))
```

Focus on line 2. The expression or statement to investigate is `propose("hello")`.

```bash
python example.py
```

Expected output on the reference setup

```text
None
```



## 3. Your turn

Request a health check for api using the exact words health api. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
{'name': 'health', 'arguments': {'host': 'api'}}
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
from ops import propose
print(propose("health api"))
```

Ask to restart api. The router should decline. Inspect the returned proposal before execution.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Assemble a grounded answer](../../module-11/lecture-59/README.md)

[Next • Inspect function arguments](../../module-12/lecture-61/README.md)
