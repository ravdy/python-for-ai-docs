# Python for AI • From server alerts to an operations assistant

**Valaxy Technologies** · Beginner · 13 modules · 68 hands-on labs · 3h 1m 39s of course video

A checkout service times out. Five log lines arrive, two describe the same error and one mentions an error that already cleared. Can you isolate the evidence, find a relevant runbook and suggest a next check without claiming to know the cause?

Start with a single print statement. Finish with an incident report that another engineer can review.

**[Set up Python](SETUP.md) → [Start lecture 1](module-01/lecture-01/README.md) → [Project milestones](projects/README.md) → [Knowledge checks](QUIZZES.md)**

## Get the practice files

1. Download the ZIP attached to your Udemy lecture, or open [ravdy/python-for-ai-docs](https://github.com/ravdy/python-for-ai-docs) and choose **Code → Download ZIP**. You need only one copy.
2. Extract the archive and open the folder containing this README and SETUP.md in VS Code. GitHub usually names it `python-for-ai-docs-main`. The course attachment may use `Python-for-AI-docs`.
3. Follow [SETUP.md](SETUP.md) before running your first example. If Python is new to you, you can watch lectures 4–7 for setup help and then return to lecture 1.

## Your first three labs

| Step | What carries over | What you will do |
|---|---|---|
| [1 · Describe the incident](module-01/lecture-01/README.md) | An online checkout timed out. | Combine the service name and symptom into one message. |
| [2 · Decide when to alert](module-01/lecture-02/README.md) | The incident message tells us what happened. Now we need a rule. | Compare CPU usage to 85% and decide whether equality counts. |
| [3 · Check the evidence](module-01/lecture-03/README.md) | A rule can flag a problem without proving its cause. | Trace the timeout to a troubleshooting guide and display the suggested next check. |

## Who can start?

Cloud, DevOps, support and system administration experience helps you recognize the examples. No programming, mathematics beyond arithmetic, Kubernetes cluster, cloud account or paid key is required for the core track. You need a laptop, Python and a text editor. Download and extract the whole repository before running code.

## What you will build

- Write functions that classify utilization at exact thresholds.
- Clean noisy log lines and exchange structured data with an API.
- Keep chat history, estimate a token budget and reject malformed output.
- Retrieve a cited passage and decline ambiguous matches.
- Limit a diagnostic tool to approved inputs and export a JSON report.

## Choose your path

**Core practice** runs with Python alone after installation. The examples use synthetic logs, simulated HTTP responses, a rule-based client and a small hand-built vector representation. These exercises make each step inspectable. They do not perform model inference.

**[Real library labs](projects/EXTENSIONS.md)** add requests, YAML, Pydantic, Chroma, a hosted LLM and Streamlit. The hosted exercises can cost money. All extensions are optional. Use fictional data throughout.

## Study map

The recorded video runtime is approximately **3h 1m 39s** (71 videos, including the introduction, resource orientation and concluding bonus lecture; excluding the separate 1m 29s promo). The table below lists measured video durations, rounded to the nearest second. Allow an extra 5–15 minutes per exercise and more time for the projects.

| Module | Workshop | Lectures | Video |
|---:|---|---:|---:|
| Start here | Course introduction and resources | 2 videos | 3m 16s |
| 1 | [Orientation](module-01/README.md) | 1–3 | 14m 09s |
| 2 | [Development environment](module-02/README.md) | 4–7 | 15m 15s |
| 3 | [Python fundamentals](module-03/README.md) | 8–13 | 14m 41s |
| 4 | [Data structures](module-04/README.md) | 14–19 | 13m 46s |
| 5 | [Decisions and loops](module-05/README.md) | 20–24 | 12m 02s |
| 6 | [Functions and modules](module-06/README.md) | 25–30 | 14m 04s |
| 7 | [Files and configuration](module-07/README.md) | 31–36 | 14m 22s |
| 8 | [HTTP and API integration](module-08/README.md) | 37–42 | 14m 20s |
| 9 | [Reliable Python](module-09/README.md) | 43–47 | 12m 00s |
| 10 | [Generative AI in Python](module-10/README.md) | 48–54 | 17m 06s |
| 11 | [Retrieval and RAG](module-11/README.md) | 55–59 | 12m 18s |
| 12 | [AI tools and agents](module-12/README.md) | 60–63 | 9m 38s |
| 13 | [OpsAI capstone](module-13/README.md) | 64–68 | 13m 40s |
| Closing | Congratulations and next steps (bonus lecture) | 69 | 1m 02s |

## How to practise

1. Read the goal and predict the example output before running it.
2. Type the example into practice.py, then change one input. Keep the supplied files as a clean reference.
3. Open exercise.py, replace the placeholder and save. Run python check.py from that lecture folder.
4. Compare with the worked solution only after your own attempt. A passing sample is just the first test. Try the second input in the solution notes.
5. At the end of each module, rebuild one task without copying. Use the quizzes to identify what to repeat.

Each folder is self-contained. Local copies of ops.py and runbooks are intentional. Edit projects/ops.py for the final project. No changes to earlier lectures are required.

## A two-week route

Days 1–4 cover modules 1–5. Days 5–8 cover modules 6–9. Days 9–12 cover modules 10–12. Reserve days 13–14 for the capstone and a fresh incident. Take extra days if you cannot yet explain the output of your last exercise.

## Validation

The core examples and solutions were exercised with Python 3.12 on macOS. Checks compare displayed output against the reference for the supplied input. They do not assess code style or general correctness. Third-party examples were syntax-checked only. Other operating systems and live services need their own test before recording.
