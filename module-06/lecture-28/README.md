[Course](../../README.md) / [Module 6](../README.md)

# 28 • Override defaults

**7 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Return a reusable result](../../module-06/lecture-27/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Use a warning limit of 80 for this call only.

## 1. Understand the example

A default applies when the caller omits an argument. Keyword arguments document the meaning of a number at the call site.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
def alert(cpu, limit=90):
    return cpu >= limit

print(alert(82))
```

Focus on line 4. The expression or statement to investigate is `alert(82)`.

```bash
python example.py
```

Expected output on the reference setup

```text
False
```



## 3. Your turn

Use a warning limit of 80 for this call only. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
True
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
def alert(cpu, limit=90):
    return cpu >= limit

print(alert(82, limit=80))
```

Call alert(82) again. A one-off override leaves the original default unchanged.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Return a reusable result](../../module-06/lecture-27/README.md)

[Next • Describe a tool](../../module-06/lecture-29/README.md)
