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
`REQUIREMENTS.md` or `BRIEF.md`, or any `.pdf`, in the repo root and then in
`docs/`, `doc/`, `documents/` and `.github/`; then an earlier
`factory/problem.md`; then `README.md`, followed to the PDF it names if it
names one. If it prints `README.md` and the repo clearly has a brief somewhere
else, pass that path yourself rather than planning from a README.

**The second command takes several minutes** — it is one model call reading the
brief and the codebase, and it prints nothing until it is done. Run it with a
timeout of at least ten minutes (`600000` ms if your shell tool counts in
milliseconds) and do not interrupt it. Killing it wastes the whole call: the
tokens are spent, nothing is written, and
`factory/jobs/bootstrap/logs/` is left with a `*.prompt.md` that has no
`*.reply.md` beside it — that pair is how you tell a timeout from a failure.
Retrying with the same short timeout only spends the call again.

If `factory/issues.md` already holds a queue, say so and ask me before running
the planner: it replaces the file, so a re-plan can only give a different split
of the same brief, and it will overwrite issues I have edited by hand.

The planner writes `factory/issues.md` itself. Don't write it yourself and
don't edit what it wrote.

When it finishes, run `factory/bin/issues list` and show me the queue, then say
in one line that I should read `factory/issues.md` and edit it before running
`/factory run` — the planner's split is a starting point, not a decision.
