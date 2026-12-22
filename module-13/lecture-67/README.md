[Course](../../README.md) / [Module 13](../README.md)

# 67 • Build the Streamlit interface

**10 min video plan** · Allow another 5–15 minutes to type and experiment.

**Before you start** — You should be comfortable with [Join evidence and diagnostics](../../module-13/lecture-66/README.md). Python 3.12 is recommended. No additional packages are required for the core lab.

**Your goal** — Serialize the entire report with two-space indentation.

## 1. Understand the example

First prepare the JSON that the page will display and download. Then open projects/app.py and follow the Streamlit launch instructions in the project guide. Uploaded text stays local.

Local resources • [ops.py](ops.py) · [runbooks](runbooks). Keep these beside your script.

## 2. Predict, type and run

Open a terminal in this lecture folder. Read the code, predict the output, then type it into a file named `practice.py` or run [example.py](example.py).

```python
import json
from ops import report
data = report("ERROR registry denied")
print(json.dumps(data["source"]))
```

Focus on line 4. The expression or statement to investigate is `json.dumps(data["source"])`.

```bash
python example.py
```

Expected output on the reference setup

```text
"image.md"
```



## 3. Your turn

Serialize the entire report with two-space indentation. Open [exercise.py](exercise.py), replace `...` and save. Use the supplied inputs. Avoid hardcoding the printed answer.

```bash
python exercise.py
python check.py
```

Target output

```text
{
  "mode": "offline simulation",
  "evidence": [
    "ERROR registry denied"
  ],
  "source": "image.md",
  "next": "For an image pull failure, verify the registry path and tag.",
  "health": {
    "host": "api",
    "cpu": 85
  },
  "cause": "unconfirmed"
}
```

The check compares the printed result for this sample. Remove debugging prints before checking. If you see a traceback, read the last line first and inspect the indicated line in your file.

<details>
<summary>Show the worked solution and a second test</summary>

```python
import json
from ops import report
data = report("ERROR registry denied")
print(json.dumps(data, indent=2))
```

In the browser compare the downloaded report with the displayed fields.

Compare your script with [solution.py](solution.py). Restore the sample inputs after experimenting.

</details>


### Project workshop

Open the [project guide](../../projects/README.md) and run the matching milestone from the course root.

### Extension

Follow the corresponding [package lab](../../projects/EXTENSIONS.md) to try the real library. The core example above runs entirely offline.

[Previous • Join evidence and diagnostics](../../module-13/lecture-66/README.md)

[Next • Test unknown incidents](../../module-13/lecture-68/README.md)
