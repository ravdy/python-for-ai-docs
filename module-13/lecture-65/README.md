[Course](../../README.md) / [Module 13](../README.md)

# 65 • Integrate log analysis

**10 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Map the application](../../module-13/lecture-64/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Display the count of distinct errors.

## 1. Understand the example

Exact duplicates add noise. The engine preserves first-seen order while filtering repeated error lines. Keep counts separately in production if frequency matters.

Local resources • [ops.py](ops.py) · [runbooks](runbooks). Keep these beside your script.

## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
from ops import report
logs = "INFO ready\\nERROR disk full\\nERROR disk full"
print(report(logs)["evidence"])
```

Focus on line 3. The expression or statement to investigate is `report(logs)["evidence"]`.

```bash
python example.py
```

Expected output on the reference setup

```text
[]
```



## 3. Your turn

Display the count of distinct errors. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
0
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
from ops import report
logs = "INFO ready\\nERROR disk full\\nERROR disk full"
print(len(report(logs)["evidence"]))
```

Add a second distinct disk error. Confirm the count rises to two.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>


### Project workshop

Open the [project guide](../../projects/README.md) and run the matching milestone from the course root.

[Previous • Map the application](../../module-13/lecture-64/README.md)

[Next • Join evidence and diagnostics](../../module-13/lecture-66/README.md)
