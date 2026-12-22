[Course](../../README.md) / [Module 3](../README.md)

# 12 • Compare readings

**8 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Build a prompt with f-strings](../../module-03/lecture-11/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Check whether utilization reaches 90 percent.

## 1. Understand the example

Arithmetic produces numbers. Comparisons produce Boolean results. Equality uses two equals signs. A single equals sign assigns a value.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
used = 72
total = 80
percent = used / total * 100
print(percent)
```

Focus on line 4. The expression or statement to investigate is `percent`.

```bash
python example.py
```

Expected output on the reference setup

```text
90.0
```



## 3. Your turn

Check whether utilization reaches 90 percent. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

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
used = 72
total = 80
percent = used / total * 100
print(percent >= 90)
```

Try 71. A zero capacity would cause division by zero, so check it before calculating in a real monitor.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Build a prompt with f-strings](../../module-03/lecture-11/README.md)

[Next • Convert user input](../../module-03/lecture-13/README.md)
