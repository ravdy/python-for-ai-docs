[Course](../../README.md) / [Module 6](../README.md)

# 26 • Pass arguments

**7 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Define and call a function](../../module-06/lecture-25/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Report db at 92 percent.

## 1. Understand the example

A parameter is the name inside the function. An argument is the supplied value. Positional arguments follow the order in the definition.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
def status(host, cpu):
    print(f"{host}: {cpu}%")

status("api", 60)
```

Focus on line 4. The expression or statement to investigate is `status("api", 60)`.

```bash
python example.py
```

Expected output on the reference setup

```text
api: 60%
```



## 3. Your turn

Report db at 92 percent. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
db: 92%
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
def status(host, cpu):
    print(f"{host}: {cpu}%")

status("db", 92)
```

Swap the arguments to observe why positional order matters.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Define and call a function](../../module-06/lecture-25/README.md)

[Next • Return a reusable result](../../module-06/lecture-27/README.md)
