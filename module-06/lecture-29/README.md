[Course](../../README.md) / [Module 6](../README.md)

# 29 • Describe a tool

**7 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Override defaults](../../module-06/lecture-28/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Call the function with 80 and display its Boolean result.

## 1. Understand the example

Annotations describe expected types to readers and tools. Python does not enforce them automatically. A docstring documents the purpose of the function.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
def healthy(cpu: int) -> bool:
    """Check whether CPU is below 80."""
    return cpu < 80

print(healthy.__doc__)
```

Focus on line 5. The expression or statement to investigate is `healthy.__doc__`.

```bash
python example.py
```

Expected output on the reference setup

```text
Check whether CPU is below 80.
```



## 3. Your turn

Call the function with 80 and display its Boolean result. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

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
def healthy(cpu: int) -> bool:
    """Check whether CPU is below 80."""
    return cpu < 80

print(healthy(80))
```

Try a quoted number. The comparison fails even though there is a type hint.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Override defaults](../../module-06/lecture-28/README.md)

[Next • Import a local module](../../module-06/lecture-30/README.md)
