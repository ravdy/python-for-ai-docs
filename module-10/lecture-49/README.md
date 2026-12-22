[Course](../../README.md) / [Module 10](../README.md)

# 49 • Configure an LLM client

**8 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Budget the context window](../../module-10/lecture-48/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Display True if the client is named offline.

## 1. Understand the example

The local client in ops.py mimics a small part of an SDK. Configure once and send multiple prompts. The optional lab shows where the real model name and secret belong.

Local resources • [ops.py](ops.py) · [runbooks](runbooks). Keep these beside your script.

## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
from ops import DemoClient
client = DemoClient()
print(client.name)
```

Focus on line 3. The expression or statement to investigate is `client.name`.

```bash
python example.py
```

Expected output on the reference setup

```text
offline
```



## 3. Your turn

Display True if the client is named offline. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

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
from ops import DemoClient
client = DemoClient()
print(client.name == "offline")
```

Inspect DemoClient before switching providers. The offline client never sends data.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>


### Extension

Follow the corresponding [package lab](../../projects/EXTENSIONS.md) to try the real library. The core example above runs entirely offline.

[Previous • Budget the context window](../../module-10/lecture-48/README.md)

[Next • Send a first prompt](../../module-10/lecture-50/README.md)
