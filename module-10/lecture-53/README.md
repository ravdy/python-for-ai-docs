[Course](../../README.md) / [Module 10](../README.md)

# 53 • Check a structured reply

**9 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Keep short conversation memory](../../module-10/lecture-52/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Return True only when severity is High and cause is unknown.

## 1. Understand the example

Parse JSON before trusting fields. Validate both shape and values. An unexpected severity must trigger review instead of silent acceptance.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
import json
raw = '{"severity":"High","cause":"unknown"}'
data = json.loads(raw)
print(data["cause"])
```

Focus on line 4. The expression or statement to investigate is `data["cause"]`.

```bash
python example.py
```

Expected output on the reference setup

```text
unknown
```



## 3. Your turn

Return True only when severity is High and cause is unknown. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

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
raw = '{"severity":"High","cause":"unknown"}'
data = json.loads(raw)
print(data.get("severity") == "High" and data.get("cause") == "unknown")
```

Try malformed JSON and catch json.JSONDecodeError. Review projects/ops.py for final report validation.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>


### Extension

Follow the corresponding [package lab](../../projects/EXTENSIONS.md) to try the real library. The core example above runs entirely offline.

[Previous • Keep short conversation memory](../../module-10/lecture-52/README.md)

[Next • Project 3 • Analyze incidents](../../module-10/lecture-54/README.md)
