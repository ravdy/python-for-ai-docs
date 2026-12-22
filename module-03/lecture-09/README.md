[Course](../../README.md) / [Module 3](../README.md)

# 09 • Variables and types

**8 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Syntax and indentation](../../module-03/lecture-08/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Display the type name of latency.

## 1. Understand the example

A variable names a value. Text, counts, fractional values, flags and missing readings are represented by str, int, float, bool and None. A missing reading differs from zero.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
host = "api"
retries = 3
latency = 0.25
healthy = False
reading = None
print(type(host).__name__)
```

Focus on line 6. The expression or statement to investigate is `type(host).__name__`.

```bash
python example.py
```

Expected output on the reference setup

```text
str
```



## 3. Your turn

Display the type name of latency. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
float
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
host = "api"
retries = 3
latency = 0.25
healthy = False
reading = None
print(type(latency).__name__)
```

Try quoting 0.25. The value now holds characters.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Syntax and indentation](../../module-03/lecture-08/README.md)

[Next • Normalize log text](../../module-03/lecture-10/README.md)
