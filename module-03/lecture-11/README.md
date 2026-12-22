[Course](../../README.md) / [Module 3](../README.md)

# 11 • Build a prompt with f-strings

**8 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Normalize log text](../../module-03/lecture-10/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Format the exact text Analyze checkout: timeout from the variables.

## 1. Understand the example

An f prefix substitutes expressions inside braces when the string is created. Separate the instruction from evidence so a reviewer can trace the answer.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
service = "checkout"
error = "timeout"
print(f"Service: {service}")
```

Focus on line 3. The expression or statement to investigate is `f"Service: {service}"`.

```bash
python example.py
```

Expected output on the reference setup

```text
Service: checkout
```



## 3. Your turn

Format the exact text Analyze checkout: timeout from the variables. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
Analyze checkout: timeout
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
service = "checkout"
error = "timeout"
print(f"Analyze {service}: {error}")
```

Rename checkout. If the prompt stays unchanged, check for a missing f or hardcoded text.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Normalize log text](../../module-03/lecture-10/README.md)

[Next • Compare readings](../../module-03/lecture-12/README.md)
