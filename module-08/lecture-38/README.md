[Course](../../README.md) / [Module 8](../README.md)

# 38 • Retrieve a service

**8 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Choose a method](../../module-08/lecture-37/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Fetch the inventory at /servers.

## 1. Understand the example

The path identifies a resource. Unpack the response before reading the body. The optional HTTP lab replaces the simulator with an actual server on your laptop.

Local resources • [api.py](api.py). Keep these beside your script.

## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
from api import request
code, body = request("GET", "/health")
print(code, body)
```

Focus on line 2. The expression or statement to investigate is `"/health"`.

```bash
python example.py
```

Expected output on the reference setup

```text
200 {'ready': True}
```



## 3. Your turn

Fetch the inventory at /servers. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
200 {'items': [{'name': 'api', 'cpu': 85}, {'name': 'db', 'cpu': 95}]}
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
from api import request
code, body = request("GET", "/servers")
print(code, body)
```

Compare the two body shapes. A success code alone tells you nothing about the returned fields.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>


### Extension

Follow the corresponding [package lab](../../projects/EXTENSIONS.md) to try the real library. The core example above runs entirely offline.

[Previous • Choose a method](../../module-08/lecture-37/README.md)

[Next • Extract response fields](../../module-08/lecture-39/README.md)
