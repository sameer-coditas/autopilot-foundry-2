---
description: Turn this repo's problem statement into factory/issues.md
---
Split this repo's problem statement into the factory's queue.

Run exactly these two, and show me their output:

```bash
factory/bin/problem text "${ARGUMENTS:-$(factory/bin/problem find)}"
factory/bin/agent planner bootstrap -- Repo: $(pwd). Problem statement: <what the first command printed>. Author: $(git config user.name). Date: $(date +%F). Write $(pwd)/factory/issues.md.
```

The first command is the one that handles a **PDF**: it extracts the text into
`factory/problem.md` and prints the path to use. A file that is already text is
passed straight through, so running it is never wrong. If it says the PDF is
scanned, stop and tell me — the planner would be planning from an empty brief.

`factory/bin/problem find` locates the statement when `$ARGUMENTS` is empty:
`PROBLEM.md`, `PROBLEM_STATEMENT.md`, `CHALLENGE.md`, `TASK.md`,
`REQUIREMENTS.md` or `BRIEF.md` in the repo root, any `.pdf` there, then
`README.md`.

The planner writes `factory/issues.md` itself. Don't write it yourself and
don't edit what it wrote.

When it finishes, run `factory/bin/issues list` and show me the queue, then say
in one line that I should read `factory/issues.md` and edit it before running
`/factory run` — the planner's split is a starting point, not a decision.
