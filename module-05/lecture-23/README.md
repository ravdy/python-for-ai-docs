[Course](../../README.md) / [Module 5](../README.md)

# 23 • Stop a chat loop

**8 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Project 1 • Analyze a fleet](../../module-05/lecture-22/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Recognize the exit command regardless of case.

## 1. Understand the example

A while loop repeats while its condition holds. continue skips the current turn. break ends the loop. Removing an item each turn guarantees progress.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
turns = ["hi", "", "EXIT", "later"]
while turns:
    text = turns.pop(0)
    if not text:
        continue
    if text == "exit":
        break
    print(text)
```

Focus on line 6. The expression or statement to investigate is `text == "exit"`.

```bash
python example.py
```

Expected output on the reference setup

```text
hi
EXIT
later
```



## 3. Your turn

Recognize the exit command regardless of case. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
hi
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
turns = ["hi", "", "EXIT", "later"]
while turns:
    text = turns.pop(0)
    if not text:
        continue
    if text.lower() == "exit":
        break
    print(text)
```

Move EXIT to the front. No message should print.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Project 1 • Analyze a fleet](../../module-05/lecture-22/README.md)

[Next • Filter alerts with a comprehension](../../module-05/lecture-24/README.md)
