# Contributor guide

Contributions of code, docs, translations and real-hardware verification results are welcome.

| Page | Content |
|---|---|
| [Coding style](coding-style.md) | File layout, naming, formatting, comments |
| [Working with AI](ai.md) | How to talk to an AI assistant, what to expect, example prompts |

## Fastest way to start

1. Read the [architecture](../dev/architecture.md) and `AGENTS.md`.
2. Follow [Build](../dev/build.md) to run the PC mock version.
3. Pick a small item (change a string, reorder something, add a translation or doc, verify one feature on hardware).
4. One commit per item, then open a PR.

!!! tip "You can contribute without hardware"
    The frontend can be developed and verified with screenshots on a PC using the mock backend; the backend runs unit and integration tests on Linux / WSL.
