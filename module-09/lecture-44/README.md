[Course](../../README.md) / [Module 9](../README.md)

# 44 • Understand a client object

**8 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Catch expected failures](../../module-09/lecture-43/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Call the ping method and display the result.

## 1. Understand the example

A class describes behavior. An instance is an object created by calling the class. A method receives that object as self.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
class Client:
    def ping(self):
        return "ready"

client = Client()
print(type(client).__name__)
```

Focus on line 6. The expression or statement to investigate is `type(client).__name__`.

```bash
python example.py
```

Expected output on the reference setup

```text
Client
```



## 3. Your turn

Call the ping method and display the result. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
ready
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
class Client:
    def ping(self):
        return "ready"

client = Client()
print(client.ping())
```

Remove the parentheses after ping. You get a method reference instead of its result.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Catch expected failures](../../module-09/lecture-43/README.md)

[Next • Store state in a constructor](../../module-09/lecture-45/README.md)
