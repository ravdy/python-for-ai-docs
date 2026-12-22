[Course](../../README.md) / [Module 4](../README.md)

# 14 • Create a list

**8 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Convert user input](../../module-03/lecture-13/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Read the last host even if another one is added.

## 1. Understand the example

A list stores ordered items. Index zero means the first element. Negative indices count back from the end.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
hosts = ["api", "db", "worker"]
print(hosts[0])
```

Focus on line 2. The expression or statement to investigate is `hosts[0]`.

```bash
python example.py
```

Expected output on the reference setup

```text
api
```



## 3. Your turn

Read the last host even if another one is added. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
worker
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
hosts = ["api", "db", "worker"]
print(hosts[-1])
```

Try index 3 before adding a host. An IndexError means the position does not exist.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Convert user input](../../module-03/lecture-13/README.md)

[Next • Update a queue](../../module-04/lecture-15/README.md)
