[Course](../../README.md) / [Module 3](../README.md)

# 13 • Convert user input

**7 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Compare readings](../../module-03/lecture-12/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Calculate the charge by multiplying the numeric count by the rate and dividing by one million.

## 1. Understand the example

input returns text. Simulate a pasted token count first, then replace the quoted number with input("Tokens: "). Pricing here is fictional and per million tokens.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
tokens = "2500"
rate = 2.0
print(int(tokens))
```

Focus on line 3. The expression or statement to investigate is `int(tokens)`.

```bash
python example.py
```

Expected output on the reference setup

```text
2500
```



## 3. Your turn

Calculate the charge by multiplying the numeric count by the rate and dividing by one million. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
0.005
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
tokens = "2500"
rate = 2.0
print(int(tokens) * rate / 1_000_000)
```

Expect a fractional cost. Try abc to see why validation matters.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Compare readings](../../module-03/lecture-12/README.md)

[Next • Create a list](../../module-04/lecture-14/README.md)
