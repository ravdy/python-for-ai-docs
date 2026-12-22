[Course](../../README.md) / [Module 4](../README.md)

# 19 • Tuples and sets

**4 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Store a conversation](../../module-04/lecture-18/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Display unique alerts in alphabetical order as a list.

## 1. Understand the example

A tuple groups fixed fields. A set removes duplicates and has no guaranteed display order. Sorting makes output predictable.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
endpoint = ("api", 443)
alerts = ["disk", "cpu", "disk"]
print(endpoint[1])
```

Focus on line 3. The expression or statement to investigate is `endpoint[1]`.

```bash
python example.py
```

Expected output on the reference setup

```text
443
```



## 3. Your turn

Display unique alerts in alphabetical order as a list. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
['cpu', 'disk']
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
endpoint = ("api", 443)
alerts = ["disk", "cpu", "disk"]
print(sorted(set(alerts)))
```

Add another disk alert. The unique output should stay the same.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Store a conversation](../../module-04/lecture-18/README.md)

[Next • Classify CPU pressure](../../module-05/lecture-20/README.md)
