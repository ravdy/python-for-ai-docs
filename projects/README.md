# OpsAI • Project workshop

[Course](../README.md) · [Optional packages](EXTENSIONS.md)

Run commands from the **course root**. For each milestone, first implement the requirements in a separate practice file inside projects. Then open the reference file. The fixtures describe a fictional service. Keep confidential information out of this repository.

## Preview • Lecture 3

Run `python projects/analyze.py`. Find the observed event, the supporting filename and the next check. The cause should remain unconfirmed. Come back to explain each field after lecture 68.

## Project 1 • Fleet health • Lectures 20–24

Use rows (web, 65, 70), (api, 85, 72) and (db, 95, 91) for name, CPU and memory. For each row find the larger reading. At 90 or above print Critical, at 80 or above print Warning, otherwise print Healthy.

Run `python projects/health.py`. Compare with [the reference](health.py). Expected labels in order are Healthy, Warning and Critical. Add a server with CPU 20 and memory 90. A CPU-only implementation will miss it.

## Project 2 • Clean a noisy log • Lectures 31–36

Inspect [application.log](application.log). Ignore every line that does not start with ERROR followed by a space after trimming. Preserve the first occurrence of each distinct error and serialize the result as JSON.

Run `python projects/logs.py`. Expect one string, ERROR timeout. Read [logs.py](logs.py) and errors in [ops.py](ops.py). The dictionary keys preserve insertion order and collapse duplicates. Add another distinct ERROR line to a copy and predict the count. Keep a separate count if repeats matter to your investigation.

## Project 3 • Evidence and recommendations • Lectures 48–54

Run `python projects/chat.py`. Type timeout, disk, history and exit in order. It remembers two question-answer pairs. The offline client looks up each question independently. The live chat extension resends conversation context.

Build an analyzer that calls errors, passes only the retained evidence to retrieve and returns source and advice. Run `python projects/analyze.py --host db`. Compare with [analyze.py](analyze.py). Expect network.md and CPU 95. For actual model output try [the hosted report lab](EXTENSIONS.md).

## Capstone • Build in five passes • Lectures 64–68

1. Sketch a report with mode, evidence, source, next, health and cause. Decide which values are observations.
2. Use a local copy of application.log. Add INFO ERROR cleared. It must not appear in the evidence.
3. Connect retrieve and dispatch from ops.py. Mix disk and timeout in one error. With equal scores require review. Never run user-supplied commands.
4. Render the same dictionary in [app.py](app.py) following the [UI setup](EXTENSIONS.md), or use the CLI below to save it without Streamlit.
5. Run the regression checks. Open [checks.py](checks.py) and explain how each case could fail.

```bash
python projects/analyze.py projects/application.log --host db > incident.json
python projects/checks.py
```

The export overwrites incident.json in your current directory. Use a new filename to preserve earlier runs.

| Fresh log content | Source | Why |
|---|---|---|
| ERROR disk full | disk.md | One matching concept |
| ERROR ImagePullBackOff | image.md | Image alias |
| ERROR timeout disk | unresolved | Tie |
| INFO timeout | unresolved | No retained errors |
| ERROR mystery | unresolved | No matching vocabulary |

For a new case save a UTF-8 file named case.log at the root. Run `python projects/analyze.py case.log`. In PowerShell use a plain text editor to inspect the report if console output encoding differs.

### Independent challenge

Support a fourth category for DNS. Create projects/runbooks/dns.md with the text “For DNS errors, check the configured resolver.” Add a fourth set containing dns and resolver to GROUPS in projects/ops.py. Add the assertion below to checks.py and confirm all earlier cases still work.

```python
assert report("ERROR DNS lookup failed")["source"] == "dns.md"
```

### Completion criteria

Award two points each for accurate filtering, correct references, abstention on unknown input, rejected unauthorized tools and a reproducible JSON export. Aim for 10/10. Be ready to explain why an alert can be genuine even when the cause remains unknown.
