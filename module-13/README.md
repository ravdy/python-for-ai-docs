[Course home](../README.md)

# Module 13 • OpsAI capstone

Combine your log filter, runbook search and approved tools into one report.

**Outcome** — Combine prior labs into a local application and evaluate it against known incidents.

**Start here** — [Module 12](../module-12/README.md). Use the same Python environment for all lectures. Each lab has a fresh copy of its inputs.

```mermaid
flowchart TD
A[CLI or Streamlit] --> B[Report function]
B --> C[Filter logs]
C --> D[Retrieve passage]
B --> E[Read health]
D --> F[JSON report]
E --> F
```

## Workshop • 45 planned video minutes

| # | Lecture | Video |
|---|---|---:|
| 64 | [Map the application](lecture-64/README.md) | 7 min |
| 65 | [Integrate log analysis](lecture-65/README.md) | 10 min |
| 66 | [Join evidence and diagnostics](lecture-66/README.md) | 10 min |
| 67 | [Build the Streamlit interface](lecture-67/README.md) | 10 min |
| 68 | [Test unknown incidents](lecture-68/README.md) | 8 min |

## Completion checkpoint

- [ ] Run the examples and complete all 5 exercises.
- [ ] Rebuild the last exercise from a blank file with a different input.
- [ ] Explain the result to a teammate and identify one case where it could fail.
