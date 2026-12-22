[Course](../../README.md) / [Module 1](../README.md)

# 01 • Your first incident

**5 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — Complete the [setup](../../SETUP.md) or read the walkthrough first. Python 3.12 is recommended. No additional packages are required for the core lab.

## Why this lab matters

Imagine a customer trying to pay in an online store. Checkout takes too long to respond. Your teammate needs two facts, the affected service and the observed symptom. The starter program displays just the service. Your exercise will add the symptom.

Open `module-01/lecture-01` in the extracted folder. Start with `example.py`, make changes in `exercise.py` and run `python check.py` in that folder.

**Your goal** — Print both fields separated by a colon and space.

## 1. Understand the example

A service name identifies the affected component. A symptom records what happened. Put both in a handover before offering an explanation.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
service = "checkout"
symptom = "timeout"
print(service)
```

Focus on line 3. The expression or statement to investigate is `service`.

```bash
python example.py
```

Expected output on the reference setup

```text
checkout
```



## 3. Your turn

Print both fields separated by a colon and space. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
checkout: timeout
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
service = "checkout"
symptom = "timeout"
print(service + ": " + symptom)
```

Concatenation keeps the order you choose. Try reversing the two names.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Next • Where Python fits in AI](../../module-01/lecture-02/README.md)
