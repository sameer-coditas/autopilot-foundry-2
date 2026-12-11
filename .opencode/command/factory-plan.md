---
description: Turn this repo's problem statement into factory/issues.md
---
Split this repo's problem statement into the factory's queue.

Run exactly this and show me its output:

```bash
factory/bin/agent planner bootstrap -- Repo: $(pwd). Problem statement: $ARGUMENTS. Author: $(git config user.name). Date: $(date +%F). Write $(pwd)/factory/issues.md.
```

If `$ARGUMENTS` is empty, find the problem statement first — `PROBLEM.md`,
`PROBLEM_STATEMENT.md`, `CHALLENGE.md`, `TASK.md` or `REQUIREMENTS.md` in the
repo root, falling back to `README.md` — and use that path.

The planner writes `factory/issues.md` itself. Don't write it yourself and
don't edit what it wrote.

When it finishes, run `factory/bin/issues list` and show me the queue, then say
in one line that I should read `factory/issues.md` and edit it before running
`/factory run` — the planner's split is a starting point, not a decision.
