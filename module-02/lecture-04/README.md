[Course](../../README.md) / [Module 2](../README.md)

# 04 • Install and identify Python

**8 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Preview the final report](../../module-01/lecture-03/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Display the major and minor numbers as a pair.

## 1. Understand the example

Follow the setup guide first. An interpreter runs a Python file. Several versions can coexist. The major and minor numbers identify compatibility, while the final number records fixes.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
import sys
v = sys.version_info
print(v.major)
```

Focus on line 3. The expression or statement to investigate is `v.major`.

```bash
python example.py
```

Expected output on the reference setup

```text
3
```

Output varies by Python version or active environment.

## 3. Your turn

Display the major and minor numbers as a pair. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
(3, 12)
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
import sys
v = sys.version_info
print((v.major, v.minor))
```

The version depends on your installation. Compare it to python --version.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Preview the final report](../../module-01/lecture-03/README.md)

[Next • Run a script in VS Code](../../module-02/lecture-05/README.md)
