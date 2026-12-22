[Course](../../README.md) / [Module 5](../README.md)

# 24 • Filter alerts with a comprehension

**8 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Stop a chat loop](../../module-05/lecture-23/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Keep warnings only, from 80 inclusive to 90 exclusive.

## 1. Understand the example

Read a comprehension as a loop with an optional test followed by an output expression. It creates a new list without changing the input.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
values = [65, 80, 89, 90, 98]
print([v for v in values if v >= 90])
```

Focus on line 2. The expression or statement to investigate is `[v for v in values if v >= 90]`.

```bash
python example.py
```

Expected output on the reference setup

```text
[90, 98]
```



## 3. Your turn

Keep warnings only, from 80 inclusive to 90 exclusive. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
[80, 89]
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
values = [65, 80, 89, 90, 98]
print([v for v in values if 80 <= v < 90])
```

Compare with a for loop that appends matches. Both should return 80 and 89.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Stop a chat loop](../../module-05/lecture-23/README.md)

[Next • Define and call a function](../../module-06/lecture-25/README.md)
