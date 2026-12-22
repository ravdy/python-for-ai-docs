[Course](../../README.md) / [Module 10](../README.md)

# 52 • Keep short conversation memory

**9 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Separate instructions and evidence](../../module-10/lecture-51/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Keep only the last two question-answer pairs.

## 1. Understand the example

A list preserves turns across messages. Sending selected history supplies context. Keep complete pairs when trimming so an answer stays with its question.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
history = []
for question in ["Disk?", "CPU?", "Timeout?"]:
    history.append(("user", question))
    history.append(("assistant", "checking"))
print(history)
```

Focus on line 5. The expression or statement to investigate is `history`.

```bash
python example.py
```

Expected output on the reference setup

```text
[('user', 'Disk?'), ('assistant', 'checking'), ('user', 'CPU?'), ('assistant', 'checking'), ('user', 'Timeout?'), ('assistant', 'checking')]
```



## 3. Your turn

Keep only the last two question-answer pairs. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
[('user', 'CPU?'), ('assistant', 'checking'), ('user', 'Timeout?'), ('assistant', 'checking')]
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
history = []
for question in ["Disk?", "CPU?", "Timeout?"]:
    history.append(("user", question))
    history.append(("assistant", "checking"))
print(history[-4:])
```

Compare the full list with the slice. In production also check token usage. Try the interactive chat in projects.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>


### Project workshop

Open the [project guide](../../projects/README.md) and run the matching milestone from the course root.

### Extension

Follow the corresponding [package lab](../../projects/EXTENSIONS.md) to try the real library. The core example above runs entirely offline.

[Previous • Separate instructions and evidence](../../module-10/lecture-51/README.md)

[Next • Check a structured reply](../../module-10/lecture-53/README.md)
