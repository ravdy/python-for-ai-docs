[Course](../../README.md) / [Module 4](../README.md)

# 15 • Update a queue

**7 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Create a list](../../module-04/lecture-14/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Show the last two entries as a list.

## 1. Understand the example

append adds one item at the end. pop removes and returns an item. Slicing copies a range and excludes its upper bound.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
queue = ["api", "db"]
queue.append("cache")
print(queue[:1])
```

Focus on line 3. The expression or statement to investigate is `queue[:1]`.

```bash
python example.py
```

Expected output on the reference setup

```text
['api']
```



## 3. Your turn

Show the last two entries as a list. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
['db', 'cache']
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
queue = ["api", "db"]
queue.append("cache")
print(queue[-2:])
```

Replace append with pop() and inspect the remaining items.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Create a list](../../module-04/lecture-14/README.md)

[Next • Read a dictionary](../../module-04/lecture-16/README.md)
