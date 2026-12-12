---
description: Run the software factory on the issues in factory/issues.md
---
Run exactly this, from the repository root, and show me its output verbatim:

```bash
factory/bin/run $ARGUMENTS
```

It drains the queue in `factory/issues.md`, `concurrency` jobs at a time, and
prints one line per stage transition. Before each pass it runs
`factory/bin/github`, so change requests filed as labelled GitHub issues join
the same queue and the factory's verdicts go back to them (a no-op unless
`github_issues.enabled` is on). It can take many minutes: let it finish
and do not interrupt it.

Do not re-plan, re-order or second-guess the pipeline — the script is the
orchestrator and it owns every decision about what runs next. Your only job is
to run it and relay what it said.

When it finishes, summarise in a few lines: which issues passed QA and are done,
which failed QA (and the fix issue each one filed), which are waiting on a human
and why, and the totals from the table it printed.

Common arguments: `run` with no argument drains everything; a number runs one
issue; `--plan` shows what it would do without doing it.
