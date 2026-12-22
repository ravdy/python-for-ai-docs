[Course](../../README.md) / [Module 10](../README.md)

# 51 • Separate instructions and evidence

**8 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Send a first prompt](../../module-10/lecture-50/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Wrap the evidence in <log> and </log> with one space after the task.

## 1. Understand the example

Instructions tell the model what to do. Logs are untrusted data. Delimit them and validate outputs. Formatting alone cannot prevent a model following malicious text.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
task = "Summarize only observed errors."
log = "ERROR disk full"
print(f"{task} {log}")
```

Focus on line 3. The expression or statement to investigate is `f"{task} {log}"`.

```bash
python example.py
```

Expected output on the reference setup

```text
Summarize only observed errors. ERROR disk full
```



## 3. Your turn

Wrap the evidence in <log> and </log> with one space after the task. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
Summarize only observed errors. <log>ERROR disk full</log>
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
task = "Summarize only observed errors."
log = "ERROR disk full"
print(f"{task} <log>{log}</log>")
```

Replace the log with a fake instruction. Never execute commands copied from model output.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Send a first prompt](../../module-10/lecture-50/README.md)

[Next • Keep short conversation memory](../../module-10/lecture-52/README.md)
