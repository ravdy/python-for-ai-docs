[Course](../../README.md) / [Module 9](../README.md)

# 43 • Catch expected failures

**8 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Limit retries](../../module-08/lecture-42/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Return None for invalid text.

## 1. Understand the example

try surrounds the operation that can fail. except handles a specific failure. Keep missing metrics distinct from a genuine zero.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
def parse(text):
    try:
        return int(text)
    except ValueError:
        return 0

print(parse("bad"), parse("0"))
```

Focus on line 5. The expression or statement to investigate is `0`.

```bash
python example.py
```

Expected output on the reference setup

```text
0 0
```



## 3. Your turn

Return None for invalid text. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
None 0
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
def parse(text):
    try:
        return int(text)
    except ValueError:
        return None

print(parse("bad"), parse("0"))
```

Try a valid 85. Broad exception handlers can hide programming errors.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Limit retries](../../module-08/lecture-42/README.md)

[Next • Understand a client object](../../module-09/lecture-44/README.md)
