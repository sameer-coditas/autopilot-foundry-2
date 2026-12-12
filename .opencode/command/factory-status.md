---
description: What the factory has done and what is waiting on me
---
Run these three and show me their output:

```bash
factory/bin/job summary
factory/bin/job queue
factory/bin/job analytics
```

Then tell me, in a few lines: what passed QA and is done, what failed QA and
which issue was filed to fix it, what is waiting on a human and the specific
decision each one needs, and the token and cost totals. For a job in
`needs-human`, the question is in `factory/jobs/<id>/decision.md` — read it and
quote the ask rather than summarising it away.
