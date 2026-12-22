[Course](../../README.md) / [Module 9](../README.md)

# 47 • Validate model output with Pydantic

**7 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Log useful events](../../module-09/lecture-46/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Accept only High or Low. Missing fields must fail.

## 1. Understand the example

A schema describes required fields and acceptable values. This offline predicate checks a constrained severity. The companion Pydantic lab uses BaseModel and Literal to enforce a full schema.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
def valid(data):
    return bool(data.get("severity"))

for item in ({"severity": "High"}, {"severity": "Maybe"}, {}):
    print(valid(item))
```

Focus on line 2. The expression or statement to investigate is `bool(data.get("severity"))`.

```bash
python example.py
```

Expected output on the reference setup

```text
True
True
False
```



## 3. Your turn

Accept only High or Low. Missing fields must fail. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
True
False
False
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
def valid(data):
    return data.get("severity") in ("High", "Low")

for item in ({"severity": "High"}, {"severity": "Maybe"}, {}):
    print(valid(item))
```

A valid structure does not establish factual accuracy. Check recommendations against evidence.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>


### Extension

Follow the corresponding [package lab](../../projects/EXTENSIONS.md) to try the real library. The core example above runs entirely offline.

[Previous • Log useful events](../../module-09/lecture-46/README.md)

[Next • Budget the context window](../../module-10/lecture-48/README.md)
