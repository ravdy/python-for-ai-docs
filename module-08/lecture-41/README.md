[Course](../../README.md) / [Module 8](../README.md)

# 41 • Protect credentials

**9 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Submit a JSON payload](../../module-08/lecture-40/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Print configured if the key exists and missing otherwise.

## 1. Understand the example

An environment variable belongs to the process. Read it at runtime. Never display a token or commit a .env file. This example uses a fake value only inside this process.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
import os
os.environ["LAB_KEY"] = "demo-only"
key = os.getenv("LAB_KEY")
print(bool(key))
```

Focus on line 4. The expression or statement to investigate is `bool(key)`.

```bash
python example.py
```

Expected output on the reference setup

```text
True
```



## 3. Your turn

Print configured if the key exists and missing otherwise. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
configured
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
import os
os.environ["LAB_KEY"] = "demo-only"
key = os.getenv("LAB_KEY")
print("configured" if key else "missing")
```

Remove the assignment and try again. A real client often sends a Bearer token via an authorization header.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>


### Extension

Follow the corresponding [package lab](../../projects/EXTENSIONS.md) to try the real library. The core example above runs entirely offline.

[Previous • Submit a JSON payload](../../module-08/lecture-40/README.md)

[Next • Limit retries](../../module-08/lecture-42/README.md)
