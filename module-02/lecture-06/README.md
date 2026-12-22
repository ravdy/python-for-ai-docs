[Course](../../README.md) / [Module 2](../README.md)

# 06 • Packages and pip

**7 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Run a script in VS Code](../../module-02/lecture-05/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Print the word available when the module exists and missing otherwise.

## 1. Understand the example

An import loads a module. pip installs distributions into the selected interpreter. Run python -m pip --version then python -m pip list. Standard library modules ship with Python.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
import importlib.util
name = "json"
print(importlib.util.find_spec(name) is not None)
```

Focus on line 3. The expression or statement to investigate is `importlib.util.find_spec(name) is not None`.

```bash
python example.py
```

Expected output on the reference setup

```text
True
```



## 3. Your turn

Print the word available when the module exists and missing otherwise. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
available
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
import importlib.util
name = "json"
print("available" if importlib.util.find_spec(name) else "missing")
```

Try a made-up module. Later use python -m pip show requests after optional installation.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Run a script in VS Code](../../module-02/lecture-05/README.md)

[Next • Isolate dependencies](../../module-02/lecture-07/README.md)
