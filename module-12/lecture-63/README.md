[Course](../../README.md) / [Module 12](../README.md)

# 63 • Complete a bounded agent turn

**10 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Expose a read-only tool](../../module-12/lecture-62/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Check db instead of api.

## 1. Understand the example

A single turn proposes a tool, validates the call, reads its result and formats a reply. A one-call limit prevents runaway loops. Unknown actions must be refused.

Local resources • [ops.py](ops.py) · [runbooks](runbooks). Keep these beside your script.

## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
from ops import agent
print(agent("health api"))
```

Focus on line 2. The expression or statement to investigate is `agent("health api")`.

```bash
python example.py
```

Expected output on the reference setup

```text
api CPU: 85% (simulated)
```



## 3. Your turn

Check db instead of api. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
db CPU: 95% (simulated)
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
from ops import agent
print(agent("health db"))
```

Test health prod and restart db. Both should fail safely. Run the optional tool example for a model-selected call.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>


### Extension

Follow the corresponding [package lab](../../projects/EXTENSIONS.md) to try the real library. The core example above runs entirely offline.

[Previous • Expose a read-only tool](../../module-12/lecture-62/README.md)

[Next • Map the application](../../module-13/lecture-64/README.md)
