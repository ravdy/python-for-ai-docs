[Course](../../README.md) / [Module 3](../README.md)

# 10 • Normalize log text

**9 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Variables and types](../../module-03/lecture-09/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Return the first word in lowercase with no whitespace.

## 1. Understand the example

strip removes surrounding whitespace. lower normalizes case. split returns pieces. Methods return new strings so save the result if you need it later.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
line = "  ERROR Timeout  "
print(line.strip())
```

Focus on line 2. The expression or statement to investigate is `line.strip()`.

```bash
python example.py
```

Expected output on the reference setup

```text
ERROR Timeout
```



## 3. Your turn

Return the first word in lowercase with no whitespace. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
error
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
line = "  ERROR Timeout  "
print(line.strip().lower().split()[0])
```

Try two spaces between words. Empty lines need a guard before indexing.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Variables and types](../../module-03/lecture-09/README.md)

[Next • Build a prompt with f-strings](../../module-03/lecture-11/README.md)
