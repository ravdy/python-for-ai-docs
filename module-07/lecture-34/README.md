[Course](../../README.md) / [Module 7](../README.md)

# 34 • JSON text versus Python objects

**9 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Project 2 • Filter logs](../../module-07/lecture-33/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Check whether the error field is None.

## 1. Understand the example

JSON arrives as text. loads converts it to Python objects. JSON false becomes False and null becomes None. dumps reverses the conversion.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
import json
raw = '{"ready": false, "error": null}'
data = json.loads(raw)
print(data["ready"])
```

Focus on line 4. The expression or statement to investigate is `data["ready"]`.

```bash
python example.py
```

Expected output on the reference setup

```text
False
```



## 3. Your turn

Check whether the error field is None. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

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
import json
raw = '{"ready": false, "error": null}'
data = json.loads(raw)
print(data["error"] is None)
```

Replace double quotes around a key with single quotes to reproduce a JSONDecodeError.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Project 2 • Filter logs](../../module-07/lecture-33/README.md)

[Next • Persist a report](../../module-07/lecture-35/README.md)
