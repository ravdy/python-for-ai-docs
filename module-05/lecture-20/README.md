[Course](../../README.md) / [Module 5](../README.md)

# 20 • Classify CPU pressure

**8 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Tuples and sets](../../module-04/lecture-19/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Make 90 critical while retaining 80 as the warning boundary.

## 1. Understand the example

Python takes the first matching branch. Test the highest threshold first so a critical reading cannot be caught by a warning branch.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
cpu = 90
if cpu > 90:
    print("Critical")
elif cpu >= 80:
    print("Warning")
else:
    print("Healthy")
```

Focus on line 2. The expression or statement to investigate is `cpu > 90`.

```bash
python example.py
```

Expected output on the reference setup

```text
Warning
```



## 3. Your turn

Make 90 critical while retaining 80 as the warning boundary. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
Critical
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
cpu = 90
if cpu >= 90:
    print("Critical")
elif cpu >= 80:
    print("Warning")
else:
    print("Healthy")
```

Check 79, 80, 89 and 90. Swapping the two conditions hides critical alerts.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Tuples and sets](../../module-04/lecture-19/README.md)

[Next • Combine conditions](../../module-05/lecture-21/README.md)
