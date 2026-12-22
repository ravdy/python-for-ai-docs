[Course](../../README.md) / [Module 2](../README.md)

# 05 • Run a script in VS Code

**7 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Install and identify Python](../../module-02/lecture-04/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Greet the service by name using Hello followed by a space.

## 1. Understand the example

Open the extracted folder in VS Code. Install the Microsoft Python extension. Use Python: Select Interpreter from the Command Palette. Save the file before running it in the terminal.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
service = "gateway"
print("Hello")
```

Focus on line 2. The expression or statement to investigate is `"Hello"`.

```bash
python example.py
```

Expected output on the reference setup

```text
Hello
```



## 3. Your turn

Greet the service by name using Hello followed by a space. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
Hello gateway
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
service = "gateway"
print("Hello " + service)
```

Change gateway to api and save. Old output usually means you ran a different file.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Install and identify Python](../../module-02/lecture-04/README.md)

[Next • Packages and pip](../../module-02/lecture-06/README.md)
