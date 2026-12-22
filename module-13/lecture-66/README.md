[Course](../../README.md) / [Module 13](../README.md)

# 66 • Join evidence and diagnostics

**10 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Integrate log analysis](../../module-13/lecture-65/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Display a pair containing the source and the cpu reading under health.

## 1. Understand the example

The observed server reading and retrieved advice have different origins. A high CPU value does not prove why the connection timed out. Keep both visible for review.

Local resources • [ops.py](ops.py) · [runbooks](runbooks). Keep these beside your script.

## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
from ops import report
data = report("ERROR timeout", "db")
print(data["source"])
```

Focus on line 3. The expression or statement to investigate is `data["source"]`.

```bash
python example.py
```

Expected output on the reference setup

```text
network.md
```



## 3. Your turn

Display a pair containing the source and the cpu reading under health. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
('network.md', 95)
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
from ops import report
data = report("ERROR timeout", "db")
print((data["source"], data["health"]["cpu"]))
```

Switch to api. The CPU should change independently of the source.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>


### Project workshop

Open the [project guide](../../projects/README.md) and run the matching milestone from the course root.

[Previous • Integrate log analysis](../../module-13/lecture-65/README.md)

[Next • Build the Streamlit interface](../../module-13/lecture-67/README.md)
