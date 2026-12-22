[Course](../../README.md) / [Module 9](../README.md)

# 46 • Log useful events

**5 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Store state in a constructor](../../module-09/lecture-45/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Show informational messages as well as warnings.

## 1. Understand the example

Logging levels separate routine messages from problems. The configured level acts as a minimum. The stream here sends logs to standard output for testing.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
import logging, sys
logging.basicConfig(level=logging.WARNING, format="%(levelname)s %(message)s", stream=sys.stdout)
logging.info("started")
logging.warning("slow response")
```

Focus on line 2. The expression or statement to investigate is `logging.WARNING`.

```bash
python example.py
```

Expected output on the reference setup

```text
WARNING slow response
```



## 3. Your turn

Show informational messages as well as warnings. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
INFO started
WARNING slow response
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
import logging, sys
logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s", stream=sys.stdout)
logging.info("started")
logging.warning("slow response")
```

Try ERROR. Both lower levels disappear. Avoid including secrets in log messages.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Store state in a constructor](../../module-09/lecture-45/README.md)

[Next • Validate model output with Pydantic](../../module-09/lecture-47/README.md)
