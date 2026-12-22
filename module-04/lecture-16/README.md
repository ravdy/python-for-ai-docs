[Course](../../README.md) / [Module 4](../README.md)

# 16 • Read a dictionary

**9 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Update a queue](../../module-04/lecture-15/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Read region and use unknown if it is absent.

## 1. Understand the example

A dictionary maps unique keys to values. Brackets require a key. get accepts a fallback for optional fields.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
server = {"name": "web", "cpu": 85}
print(server["name"])
```

Focus on line 2. The expression or statement to investigate is `server["name"]`.

```bash
python example.py
```

Expected output on the reference setup

```text
web
```



## 3. Your turn

Read region and use unknown if it is absent. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
unknown
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
server = {"name": "web", "cpu": 85}
print(server.get("region", "unknown"))
```

Add region to the dictionary. The stored value should win.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Update a queue](../../module-04/lecture-15/README.md)

[Next • Navigate nested responses](../../module-04/lecture-17/README.md)
