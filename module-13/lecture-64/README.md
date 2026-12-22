[Course](../../README.md) / [Module 13](../README.md)

# 64 • Map the application

**7 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Complete a bounded agent turn](../../module-12/lecture-63/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Count the fields returned in the public report.

## 1. Understand the example

The command line and browser share one report function. Keeping presentation separate lets you test the incident logic without starting a UI. Open projects/ops.py and follow report from top to bottom.

Local resources • [ops.py](ops.py) · [runbooks](runbooks). Keep these beside your script.

## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
from ops import report
result = report("ERROR timeout")
print(sorted(result))
```

Focus on line 3. The expression or statement to investigate is `sorted(result)`.

```bash
python example.py
```

Expected output on the reference setup

```text
['cause', 'evidence', 'health', 'mode', 'next', 'source']
```



## 3. Your turn

Count the fields returned in the public report. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
6
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
from ops import report
result = report("ERROR timeout")
print(len(result))
```

Identify which fields originate in logs, documents and simulated tools.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>


### Project workshop

Open the [project guide](../../projects/README.md) and run the matching milestone from the course root.

[Previous • Complete a bounded agent turn](../../module-12/lecture-63/README.md)

[Next • Integrate log analysis](../../module-13/lecture-65/README.md)
