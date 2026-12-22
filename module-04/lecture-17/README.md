[Course](../../README.md) / [Module 4](../README.md)

# 17 • Navigate nested responses

**8 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Read a dictionary](../../module-04/lecture-16/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Select the second suggestion.

## 1. Understand the example

Follow one container at a time. A key selects a dictionary field and an integer selects a list item. Inspect the intermediate object when a path fails.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
reply = {"items": [{"text": "retry"}, {"text": "inspect"}]}
print(reply["items"][0]["text"])
```

Focus on line 2. The expression or statement to investigate is `reply["items"][0]["text"]`.

```bash
python example.py
```

Expected output on the reference setup

```text
retry
```



## 3. Your turn

Select the second suggestion. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
inspect
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
reply = {"items": [{"text": "retry"}, {"text": "inspect"}]}
print(reply["items"][1]["text"])
```

Print reply["items"] first. A list cannot be indexed by text.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Read a dictionary](../../module-04/lecture-16/README.md)

[Next • Store a conversation](../../module-04/lecture-18/README.md)
