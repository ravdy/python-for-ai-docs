[Course](../../README.md) / [Module 6](../README.md)

# 25 • Define and call a function

**8 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Filter alerts with a comprehension](../../module-05/lecture-24/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Run the check twice on separate lines.

## 1. Understand the example

def registers a named block. The body runs only when called. A function that prints a message performs an action but returns None implicitly.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
def check():
    print("Checking service")

check()
```

Focus on line 4. The expression or statement to investigate is `check()`.

```bash
python example.py
```

Expected output on the reference setup

```text
Checking service
```



## 3. Your turn

Run the check twice on separate lines. Open [exercise.py](exercise.py), replace `pass` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
Checking service
Checking service
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
def check():
    print("Checking service")

check()
check()
```

Remove both calls. Defining a function alone produces no output.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Filter alerts with a comprehension](../../module-05/lecture-24/README.md)

[Next • Pass arguments](../../module-06/lecture-26/README.md)
