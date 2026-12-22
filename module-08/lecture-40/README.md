[Course](../../README.md) / [Module 8](../README.md)

# 40 • Submit a JSON payload

**9 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Extract response fields](../../module-08/lecture-39/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Fix the field name to prompt and keep Status? as its value.

## 1. Understand the example

A POST body carries the data to process. The simulated endpoint accepts a nonempty prompt. Clients typically serialize dictionaries as JSON for transport.

Local resources • [api.py](api.py). Keep these beside your script.

## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
from api import request
payload = {"question": "Status?"}
print(request("POST", "/analyze", payload))
```

Focus on line 2. The expression or statement to investigate is `{"question": "Status?"}`.

```bash
python example.py
```

Expected output on the reference setup

```text
(400, {'error': 'prompt required'})
```



## 3. Your turn

Fix the field name to prompt and keep Status? as its value. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
(200, {'received': 'Status?'})
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
from api import request
payload = {"prompt": "Status?"}
print(request("POST", "/analyze", payload))
```

An invalid payload returns 400. Compare with an empty prompt.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>


### Extension

Follow the corresponding [package lab](../../projects/EXTENSIONS.md) to try the real library. The core example above runs entirely offline.

[Previous • Extract response fields](../../module-08/lecture-39/README.md)

[Next • Protect credentials](../../module-08/lecture-41/README.md)
