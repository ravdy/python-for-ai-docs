[Course](../../README.md) / [Module 5](../README.md)

# 21 • Combine conditions

**7 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Classify CPU pressure](../../module-05/lecture-20/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Alert when either resource reaches 90.

## 1. Understand the example

and requires both checks to pass. or accepts either. Parentheses make mixed rules readable.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
cpu = 60
memory = 94
print(cpu >= 90 and memory >= 90)
```

Focus on line 3. The expression or statement to investigate is `cpu >= 90 and memory >= 90`.

```bash
python example.py
```

Expected output on the reference setup

```text
False
```



## 3. Your turn

Alert when either resource reaches 90. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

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
cpu = 60
memory = 94
print(cpu >= 90 or memory >= 90)
```

Set both values below 90. The result should be False.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Classify CPU pressure](../../module-05/lecture-20/README.md)

[Next • Project 1 • Analyze a fleet](../../module-05/lecture-22/README.md)
