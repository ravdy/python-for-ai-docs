[Course](../../README.md) / [Module 8](../README.md)

# 37 • Choose a method

**7 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Load YAML configuration](../../module-07/lecture-36/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Check whether the code is in the 200–299 success range.

## 1. Understand the example

GET retrieves a resource. POST submits data. A response pairs a status code with a body. Here api.py simulates both sides so no request leaves your laptop.

Local resources • [api.py](api.py). Keep these beside your script.

## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
from api import request
code, body = request("GET", "/health")
print(code)
```

Focus on line 3. The expression or statement to investigate is `code`.

```bash
python example.py
```

Expected output on the reference setup

```text
200
```



## 3. Your turn

Check whether the code is in the 200–299 success range. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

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
from api import request
code, body = request("GET", "/health")
print(200 <= code < 300)
```

Try /missing. A 404 identifies an unknown route.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>


### Extension

Follow the corresponding [package lab](../../projects/EXTENSIONS.md) to try the real library. The core example above runs entirely offline.

[Previous • Load YAML configuration](../../module-07/lecture-36/README.md)

[Next • Retrieve a service](../../module-08/lecture-38/README.md)
