[Course](../../README.md) / [Module 10](../README.md)

# 50 • Send a first prompt

**8 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Configure an LLM client](../../module-10/lecture-49/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Ask about disk instead.

## 1. Understand the example

A request contains instructions or a question. The response object carries generated text. This deterministic fixture selects a runbook line so you can debug the call without cost.

Local resources • [ops.py](ops.py) · [runbooks](runbooks). Keep these beside your script.

## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
from ops import DemoClient
client = DemoClient()
reply = client.ask("timeout")
print(reply.text)
```

Focus on line 3. The expression or statement to investigate is `"timeout"`.

```bash
python example.py
```

Expected output on the reference setup

```text
For a timeout, check connectivity to the upstream service.
```



## 3. Your turn

Ask about disk instead. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
For a full disk, inspect filesystem usage and large files.
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
from ops import DemoClient
client = DemoClient()
reply = client.ask("disk")
print(reply.text)
```

Test an unknown symptom. Compare with the optional hosted request, where wording may vary.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>


### Extension

Follow the corresponding [package lab](../../projects/EXTENSIONS.md) to try the real library. The core example above runs entirely offline.

[Previous • Configure an LLM client](../../module-10/lecture-49/README.md)

[Next • Separate instructions and evidence](../../module-10/lecture-51/README.md)
