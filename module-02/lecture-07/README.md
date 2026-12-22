[Course](../../README.md) / [Module 2](../README.md)

# 07 • Isolate dependencies

**8 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Packages and pip](../../module-02/lecture-06/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Print True inside a virtual environment and False outside.

## 1. Understand the example

Create and activate the environment in the setup guide. A virtual environment keeps packages separate. A requirements file lists dependencies to install together.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
import sys
print(sys.prefix == sys.base_prefix)
```

Focus on line 2. The expression or statement to investigate is `sys.prefix == sys.base_prefix`.

```bash
python example.py
```

Expected output on the reference setup

```text
True
```

Output varies by Python version or active environment.

## 3. Your turn

Print True inside a virtual environment and False outside. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
False
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
import sys
print(sys.prefix != sys.base_prefix)
```

Run deactivate and compare, then reactivate. Save versions with python -m pip freeze > local-lock.txt.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Packages and pip](../../module-02/lecture-06/README.md)

[Next • Syntax and indentation](../../module-03/lecture-08/README.md)
