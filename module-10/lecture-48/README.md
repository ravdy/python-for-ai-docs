[Course](../../README.md) / [Module 10](../README.md)

# 48 • Budget the context window

**8 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Validate model output with Pydantic](../../module-09/lecture-47/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Calculate remaining space for the new input after all reservations.

## 1. Understand the example

Tokens are model-specific pieces of text. The context window must accommodate instructions, history, new input and generated output. Use measured counts here rather than guessing from words.



## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
window = 4096
instructions = 300
history = 900
reserved_output = 500
print(window - instructions)
```

Focus on line 5. The expression or statement to investigate is `window - instructions`.

```bash
python example.py
```

Expected output on the reference setup

```text
3796
```



## 3. Your turn

Calculate remaining space for the new input after all reservations. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
2396
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
window = 4096
instructions = 300
history = 900
reserved_output = 500
print(window - instructions - history - reserved_output)
```

Try a history larger than the window. A negative result signals a need to shorten it.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>

[Previous • Validate model output with Pydantic](../../module-09/lecture-47/README.md)

[Next • Configure an LLM client](../../module-10/lecture-49/README.md)
