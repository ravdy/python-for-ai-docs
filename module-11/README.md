[Course home](../README.md)

# Module 11 • Retrieval and RAG

Give the assistant relevant evidence before asking for an explanation.

**Outcome** — Index short documents, rank relevant passages and cite the source or abstain.

**Start here** — [Module 10](../module-10/README.md). Use the same Python environment for all lectures. Each lab has a fresh copy of its inputs.

```mermaid
flowchart TD
A[Runbooks] --> B[Document vectors]
C[Question] --> D[Query vector]
D --> E[Rank matches]
B --> E
E --> F{Single good match?}
F -->|Yes| G[Answer with citation]
F -->|No| H[Ask for evidence]
```

## Workshop • 40 planned video minutes

| # | Lecture | Video |
|---|---|---:|
| 55 | [Why supply a runbook](lecture-55/README.md) | 6 min |
| 56 | [Represent meaning numerically](lecture-56/README.md) | 8 min |
| 57 | [Generate document vectors](lecture-57/README.md) | 8 min |
| 58 | [Rank candidate passages](lecture-58/README.md) | 8 min |
| 59 | [Assemble a grounded answer](lecture-59/README.md) | 10 min |

## Completion checkpoint

- [ ] Run the examples and complete all 5 exercises.
- [ ] Rebuild the last exercise from a blank file with a different input.
- [ ] Explain the result to a teammate and identify one case where it could fail.
