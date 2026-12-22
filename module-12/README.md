[Course home](../README.md)

# Module 12 • AI tools and agents

Add a controlled way to check a reading alongside retrieved evidence.

**Outcome** — Validate a proposed tool call, run a read-only function and explain its result.

**Start here** — [Module 11](../module-11/README.md). Use the same Python environment for all lectures. Each lab has a fresh copy of its inputs.

```mermaid
flowchart TD
A[Question] --> B[Tool proposal]
B --> C{Allowed?}
C -->|Yes| D[Read simulated CPU]
C -->|No| E[Decline]
D --> F[Explain result]
```

## Workshop • 35 planned video minutes

| # | Lecture | Video |
|---|---|---:|
| 60 | [Choose a workflow or an agent](lecture-60/README.md) | 7 min |
| 61 | [Inspect function arguments](lecture-61/README.md) | 8 min |
| 62 | [Expose a read-only tool](lecture-62/README.md) | 10 min |
| 63 | [Complete a bounded agent turn](lecture-63/README.md) | 10 min |

## Completion checkpoint

- [ ] Run the examples and complete all 4 exercises.
- [ ] Rebuild the last exercise from a blank file with a different input.
- [ ] Explain the result to a teammate and identify one case where it could fail.
