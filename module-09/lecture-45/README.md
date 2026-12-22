[Course](../../README.md) / [Module 9](../README.md)

# 45 • Store state in a constructor

**7 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Understand a client object](../../module-09/lecture-44/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Configure the monitor with a limit of 80.

## 1. Understand the example

__init__ runs when an instance is initialized. self stores fields for later calls. Different instances can carry different configurations.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
class Monitor:
    def __init__(self, limit):
        self.limit = limit

    def alert(self, cpu):
        return cpu >= self.limit

monitor = Monitor(90)
print(monitor.alert(85))
```

Focus on line 8. The expression or statement to investigate is `90`.

```bash
python example.py
```

Expected output on the reference setup

```text
False
```



## 3. Your turn

Configure the monitor with a limit of 80. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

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
class Monitor:
    def __init__(self, limit):
        self.limit = limit

    def alert(self, cpu):
        return cpu >= self.limit

monitor = Monitor(80)
print(monitor.alert(85))
```

Create another instance at 95 and compare both on the same reading.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Understand a client object](../../module-09/lecture-44/README.md)

[Next • Log useful events](../../module-09/lecture-46/README.md)
