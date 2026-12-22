[Course](../../README.md) / [Module 6](../README.md)

# 27 • Return a reusable result

**8 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Pass arguments](../../module-06/lecture-26/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Include the exact critical boundary.

## 1. Understand the example

return hands a value back to the caller and ends the function. A returned Boolean can feed another condition or a test.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
def critical(cpu):
    return cpu > 90

print(critical(90), critical(89))
```

Focus on line 2. The expression or statement to investigate is `cpu > 90`.

```bash
python example.py
```

Expected output on the reference setup

```text
False False
```



## 3. Your turn

Include the exact critical boundary. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
True False
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
def critical(cpu):
    return cpu >= 90

print(critical(90), critical(89))
```

Replace return with print temporarily. Observe the extra None values in the caller.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Pass arguments](../../module-06/lecture-26/README.md)

[Next • Override defaults](../../module-06/lecture-28/README.md)
