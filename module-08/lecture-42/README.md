[Course](../../README.md) / [Module 8](../README.md)

# 42 • Limit retries

**9 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Protect credentials](../../module-08/lecture-41/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Continue on 429 and 503 only. Stop on success or a permanent error.

## 1. Understand the example

Timeouts limit waiting. A 429 indicates rate limiting. Retry only suitable requests with a bound and real backoff in production. This fixture skips sleeping.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
statuses = [429, 503, 200]
for code in statuses:
    print(code)
    if code != 429:
        break
```

Focus on line 4. The expression or statement to investigate is `code != 429`.

```bash
python example.py
```

Expected output on the reference setup

```text
429
503
```



## 3. Your turn

Continue on 429 and 503 only. Stop on success or a permanent error. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
429
503
200
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
statuses = [429, 503, 200]
for code in statuses:
    print(code)
    if code not in (429, 503):
        break
```

Insert 401 first. Repeating an unauthorized request without fixing credentials wastes time.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>


### Extension

Follow the corresponding [package lab](../../projects/EXTENSIONS.md) to try the real library. The core example above runs entirely offline.

[Previous • Protect credentials](../../module-08/lecture-41/README.md)

[Next • Catch expected failures](../../module-09/lecture-43/README.md)
