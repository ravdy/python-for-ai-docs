[Course](../../README.md) / [Module 4](../README.md)

# 18 • Store a conversation

**9 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Navigate nested responses](../../module-04/lecture-17/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Read the content of the latest message.

## 1. Understand the example

A role identifies who spoke. Content holds the message. Order preserves context. The final element can be accessed without knowing conversation length.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
history = [{"role": "user", "content": "Status?"}]
history.append({"role": "assistant", "content": "Healthy"})
print(history[-1]["role"])
```

Focus on line 3. The expression or statement to investigate is `history[-1]["role"]`.

```bash
python example.py
```

Expected output on the reference setup

```text
assistant
```



## 3. Your turn

Read the content of the latest message. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
Healthy
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
history = [{"role": "user", "content": "Status?"}]
history.append({"role": "assistant", "content": "Healthy"})
print(history[-1]["content"])
```

Append another user question. Notice why the latest message need not be an assistant reply.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Navigate nested responses](../../module-04/lecture-17/README.md)

[Next • Tuples and sets](../../module-04/lecture-19/README.md)
