[Course](../../README.md) / [Module 10](../README.md)

# 54 • Project 3 • Analyze incidents

**10 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Check a structured reply](../../module-10/lecture-53/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Print the evidence count alongside its supporting filename using a pair.

## 1. Understand the example

Read the sample, keep only error lines and pass the evidence into report. Offline recommendations come from a lookup. The hosted extension uses an actual model to summarize synthetic evidence.

Local resources • [ops.py](ops.py) · [runbooks](runbooks) · [application.log](application.log). Keep these beside your script.

## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
from ops import report
from pathlib import Path
text = Path(__file__).with_name("application.log").read_text()
result = report(text)
print(result["evidence"])
```

Focus on line 5. The expression or statement to investigate is `result["evidence"]`.

```bash
python example.py
```

Expected output on the reference setup

```text
['ERROR timeout']
```



## 3. Your turn

Print the evidence count alongside its supporting filename using a pair. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
(1, 'network.md')
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
from ops import report
from pathlib import Path
text = Path(__file__).with_name("application.log").read_text()
result = report(text)
print((len(result["evidence"]), result["source"]))
```

Replace all ERROR prefixes with INFO. Check that a recommendation is withheld.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>


### Project workshop

Open the [project guide](../../projects/README.md) and run the matching milestone from the course root.

### Extension

Follow the corresponding [package lab](../../projects/EXTENSIONS.md) to try the real library. The core example above runs entirely offline.

[Previous • Check a structured reply](../../module-10/lecture-53/README.md)

[Next • Why supply a runbook](../../module-11/lecture-55/README.md)
