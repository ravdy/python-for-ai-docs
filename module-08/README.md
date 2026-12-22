[Course home](../README.md)

# Module 8 • HTTP and API integration

The same JSON structure can arrive from an API. Learn to request and inspect it.

**Outcome** — Inspect requests, parse responses and handle errors without depending on a public service.

**Start here** — [Module 7](../module-07/README.md). Use the same Python environment for all lectures. Each lab has a fresh copy of its inputs.

```mermaid
flowchart TD
A[Python client] -->|Method and path| B[API]
B -->|Status and JSON| A
A --> C{Success?}
C -->|Yes| D[Parse fields]
C -->|No| E[Handle failure]
```

## Workshop • 50 planned video minutes

| # | Lecture | Video |
|---|---|---:|
| 37 | [Choose a method](lecture-37/README.md) | 7 min |
| 38 | [Retrieve a service](lecture-38/README.md) | 8 min |
| 39 | [Extract response fields](lecture-39/README.md) | 8 min |
| 40 | [Submit a JSON payload](lecture-40/README.md) | 9 min |
| 41 | [Protect credentials](lecture-41/README.md) | 9 min |
| 42 | [Limit retries](lecture-42/README.md) | 9 min |

## Completion checkpoint

- [ ] Run the examples and complete all 6 exercises.
- [ ] Rebuild the last exercise from a blank file with a different input.
- [ ] Explain the result to a teammate and identify one case where it could fail.
