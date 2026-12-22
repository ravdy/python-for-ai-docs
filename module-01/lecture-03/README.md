[Course](../../README.md) / [Module 1](../README.md)

# 03 • Preview the final report

**8 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Where Python fits in AI](../../module-01/lecture-02/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

## Why this lab matters

In lecture 2 a rule decided whether to alert. Now return to the timeout from lecture 1. A rule can signal trouble, but your teammate also needs a next check. This supplied offline program looks up a guide. You will change which part of its report appears.

Open `module-01/lecture-03` in the extracted folder. Start with `example.py`, make changes in `exercise.py` and run `python check.py` in that folder.

**Your goal** — Show the recommended next check instead of the filename.

## 1. Understand the example

The supplied engine filters logs, finds a runbook and assembles a report. Treat it as a black box today. The offline explanation follows rules. The source identifies which document to check.

Local resources • [ops.py](ops.py) · [runbooks](runbooks). Keep these beside your script.

## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
from ops import report
incident = report("ERROR timeout")
print(incident["source"])
```

Focus on line 3. The expression or statement to investigate is `incident["source"]`.

```bash
python example.py
```

Expected output on the reference setup

```text
network.md
```



## 3. Your turn

Show the recommended next check instead of the filename. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
For a timeout, check connectivity to the upstream service.
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
from ops import report
incident = report("ERROR timeout")
print(incident["next"])
```

Try ERROR unknown. An honest fallback is safer than inventing a diagnosis.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>


### Project workshop

Open the [project guide](../../projects/README.md) and run the matching milestone from the course root.

[Previous • Where Python fits in AI](../../module-01/lecture-02/README.md)

[Next • Install and identify Python](../../module-02/lecture-04/README.md)
