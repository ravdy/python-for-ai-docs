[Course](../../README.md) / [Module 5](../README.md)

# 22 • Project 1 • Analyze a fleet

**9 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Combine conditions](../../module-05/lecture-21/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Include warning readings starting at 80.

## 1. Understand the example

items yields a name and its reading together. Each pass handles one server. The indented print belongs to the matching branch.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
servers = {"web": 65, "api": 85, "db": 95}
for host, cpu in servers.items():
    if cpu >= 90:
        print(host, cpu)
```

Focus on line 3. The expression or statement to investigate is `cpu >= 90`.

```bash
python example.py
```

Expected output on the reference setup

```text
db 95
```



## 3. Your turn

Include warning readings starting at 80. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
api 85
db 95
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
servers = {"web": 65, "api": 85, "db": 95}
for host, cpu in servers.items():
    if cpu >= 80:
        print(host, cpu)
```

Extend the loop with the three labels from lecture 20. The complete project is in projects/health.py.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>


### Project workshop

Open the [project guide](../../projects/README.md) and run the matching milestone from the course root.

[Previous • Combine conditions](../../module-05/lecture-21/README.md)

[Next • Stop a chat loop](../../module-05/lecture-23/README.md)
