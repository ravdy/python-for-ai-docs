[Course](../../README.md) / [Module 1](../README.md)

# 02 • Where Python fits in AI

**7 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Your first incident](../../module-01/lecture-01/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

## Why this lab matters

In lecture 1 you used print to report two observations. Now keep print and change what goes inside it. Instead of displaying a message, display the answer to a yes-or-no question about a CPU reading. This separate reading is a practice example, not evidence of what caused the timeout.

Open `module-01/lecture-02` in the extracted folder. Start with `example.py`, make changes in `exercise.py` and run `python check.py` in that folder.

**Your goal** — Treat exactly 85 as a breach too.

## 1. Understand the example

AI covers decision systems. Machine learning learns from examples. A generative model produces new text. An agent can request tools. Python can check a threshold exactly before a model explains it.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
cpu = 85
print(cpu > 85)
```

Focus on line 2. The expression or statement to investigate is `cpu > 85`.

```bash
python example.py
```

Expected output on the reference setup

```text
False
```



## 3. Your turn

Treat exactly 85 as a breach too. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
True
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
cpu = 85
print(cpu >= 85)
```

Compare 84, 85 and 86. Only the boundary changes.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Your first incident](../../module-01/lecture-01/README.md)

[Next • Preview the final report](../../module-01/lecture-03/README.md)
