[Course](../../README.md) / [Module 13](../README.md)

# 68 • Test unknown incidents

**8 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Build the Streamlit interface](../../module-13/lecture-67/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Print True when source equals unresolved and False otherwise.

## 1. Understand the example

A useful test suite includes known failures, missing evidence and ambiguous questions. An unknown incident should trigger human review. A valid JSON response alone is insufficient.

Local resources • [ops.py](ops.py) · [runbooks](runbooks). Keep these beside your script.

## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
from ops import report
cases = ["ERROR timeout", "INFO ok", "ERROR mystery"]
for case in cases:
    print(report(case)["source"])
```

Focus on line 4. The expression or statement to investigate is `report(case)["source"]`.

```bash
python example.py
```

Expected output on the reference setup

```text
network.md
unresolved
unresolved
```



## 3. Your turn

Print True when source equals unresolved and False otherwise. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
False
True
True
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
from ops import report
cases = ["ERROR timeout", "INFO ok", "ERROR mystery"]
for case in cases:
    print(report(case)["source"] == "unresolved")
```

Run the project checks. Add a new runbook only after defining its acceptance tests.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>


### Project workshop

Open the [project guide](../../projects/README.md) and run the matching milestone from the course root.

[Previous • Build the Streamlit interface](../../module-13/lecture-67/README.md)
