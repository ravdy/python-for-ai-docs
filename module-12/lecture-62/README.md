[Course](../../README.md) / [Module 12](../README.md)

# 62 • Expose a read-only tool

**10 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Inspect function arguments](../../module-12/lecture-61/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Display only the cpu field of the observation.

## 1. Understand the example

The dispatch function permits one tool and known hosts only. Extra fields are rejected. The function returns simulated readings and never runs a shell command.

Local resources • [ops.py](ops.py) · [runbooks](runbooks). Keep these beside your script.

## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
from ops import dispatch
call = {"name": "health", "arguments": {"host": "api"}}
print(dispatch(call))
```

Focus on line 3. The expression or statement to investigate is `dispatch(call)`.

```bash
python example.py
```

Expected output on the reference setup

```text
{'host': 'api', 'cpu': 85}
```



## 3. Your turn

Display only the cpu field of the observation. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
85
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
from ops import dispatch
call = {"name": "health", "arguments": {"host": "api"}}
print(dispatch(call)["cpu"])
```

Add an extra argument or change the name to restart. Expect ValueError.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Inspect function arguments](../../module-12/lecture-61/README.md)

[Next • Complete a bounded agent turn](../../module-12/lecture-63/README.md)
