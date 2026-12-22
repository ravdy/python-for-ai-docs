[Course](../../README.md) / [Module 8](../README.md)

# 39 • Extract response fields

**8 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Retrieve a service](../../module-08/lecture-38/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Display the CPU reading of the second server.

## 1. Understand the example

An API may wrap a collection in a dictionary. Inspect keys, then select the list and a record. Check status before processing.

Local resources • [api.py](api.py). Keep these beside your script.

## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
from api import request
code, body = request("GET", "/servers")
if code == 200:
    print(body["items"][0]["name"])
```

Focus on line 4. The expression or statement to investigate is `body["items"][0]["name"]`.

```bash
python example.py
```

Expected output on the reference setup

```text
api
```



## 3. Your turn

Display the CPU reading of the second server. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
95
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
from api import request
code, body = request("GET", "/servers")
if code == 200:
    print(body["items"][1]["cpu"])
```

Try an out-of-range index. For arbitrary responses, iterate over items instead.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>


### Extension

Follow the corresponding [package lab](../../projects/EXTENSIONS.md) to try the real library. The core example above runs entirely offline.

[Previous • Retrieve a service](../../module-08/lecture-38/README.md)

[Next • Submit a JSON payload](../../module-08/lecture-40/README.md)
