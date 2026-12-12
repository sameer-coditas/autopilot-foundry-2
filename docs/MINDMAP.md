# Autopilot Foundry 2 — pipeline mind map

Three views of the same pipeline: the shape of the system, the path one issue
takes, and who owns each decision.

![The pipeline](mindmap.svg)

The rendered map above is [`mindmap.svg`](mindmap.svg), built from
[`mindmap.mmd`](mindmap.mmd) with `mmdc`. Paste `mindmap.mmd` into any Mermaid
viewer as-is — it has no code fence to strip.

---

## 1. The system

```mermaid
mindmap
  root((Autopilot Foundry 2))
    Queue
      factory/issues.md
        one block per issue
        status queued
        comment thread
        trust boundary is commit access
      bin/issues
        list, view, render
        set, comment, replied
      bin/github
        labelled GitHub issues in
        status, comments, close back out
        label is the same trust boundary
    Agents
      intake
        ACCEPT or NEEDS-INFO or REJECT
        rates risk and surfaces
        rescopes oversized issues
      spec-writer
        writes spec.md
        testable acceptance criteria
      builder
        code, commits, push
        opens the draft PR
      reviewers
        code lens
        security lens on security surface
        ux lens on ui surface
        ui lens on ui surface
      reconciler
        runs when 2 or more lenses object
        merges findings into one list
        rules on contradictions
      approver
        APPROVE or ESCALATE
    Models
      factory/models.json
        one model per agent
        reviewers routed by risk
        fallback model per role
        steps cap per role
        prices per model
        profiles paid and free
      bin/agent
        resolves the model
        runs opencode
        records usage.jsonl
    Spine
      bin/job
        only writer of job.json
        TRANSITIONS table
        refuses illegal moves
        concurrency slots, 3 by default
        sweep frees stalled slots
        budget ceiling for the queue
        overlap between branches
      bin/gate
        runs checks.sh
        protected paths
        pins the commit it tested
      bin/route
        risk and surfaces to lenses
      bin/selftest
        contract tests across files
    Exit
      GitHub
        factory job-id branch
        draft PR that closes the issue
        gh pr merge
      issues.md status done
    Observability
      dashboard.html
        board by stage
        tokens and cost per issue
        analytics header
      job analytics
        tokens in and out
        cost
        top model by tokens
        top model by calls
        tests passed vs failed
```

---

## 2. One issue, end to end

```
factory/issues.md
  ## [7] Add CSV export
  status: queued
        │
        ▼
  bin/job create 7 ─────────────► jobs/007-add-csv-export/
        │                          job.json · issue.md (quoted data)
        ▼
  bin/agent intake 007
    model ← models.json agents.intake
        │
        ├─ REJECT ────────► status: rejected, reason commented on the issue        ■ done
        ├─ NEEDS-INFO ────► status: needs-info, questions commented on the issue   ⏸ waits
        │                     author answers in issues.md → resume at intake
        └─ ACCEPT  risk: medium   surfaces: ui
                 │
                 ▼
         bin/route 007 ──► reviewers = { code: glm-4.6, ux: glm-4.6, ui: qwen3-30b }
                 │          (from models.json routing + surface_reviewers)
                 ▼
         bin/job advance 007 spec
                 │   comments the decision on the issue
                 │   git worktree add .worktrees/007 -b factory/007 from origin/main
                 ▼
         bin/agent spec-writer 007 ──► spec.md   (acceptance criteria)
                 │
                 ▼
    ┌──► bin/agent builder 007 --round N --port 5170
    │            │   commits · pushes · opens draft PR "Closes #7"
    │            │   STATUS: READY  │  STATUS: BLOCKED ──────────────► needs-human
    │            ▼
    │    bin/gate 007
    │      runs the MAIN checkout's checks.sh inside the worktree
    │      fails on any protected path change
    │      pins COMMIT so a stale pass can't be reused
    │      parses test counts → job.json tests
    │            │
    │      FAIL ─┘  (back to the builder with the log; no reviewer runs)
    │            │
    │          PASS
    │            ▼
    │    bin/agent code|ux|ui 007 --round N     ← all in parallel, WAIT FOR ALL
    │            │
    │   any CHANGES ─┘
    │            │
    │        all PASS
    │            ▼
    │    bin/agent approver 007
    │            │
    │      ESCALATE ──► PR marked ready · decision on the PR · status: needs-human
    │            │           └─ you merge it, or /factory <feedback> → feedback-k.md ──┐
    │         APPROVE                                                                  │
    │            ▼                                                                     │
    │    bin/job merge 007                                                             │
    │      sync with origin/main → gate again → gh pr merge                            │
    │            ▼                                                                     │
    │    bin/job qa 007  → fresh worktree on origin/main                               │
    │    bin/agent qa 007 → runs the app, Playwright per criterion, screenshots + logs │
    │      PASS ──► status: done                                              ■ merged │
    │      FAIL ──► status: qa-failed · new queued issue "Fix: …" (fixes: n)           │
    │               └─ that fix's QA PASS also moves this issue to done                │
    │      BLOCKED ─► status: needs-human · `job advance 007 qa` or `job pass 007`     │
    └──────────────────────────────────────────────────────────────────────────────────┘
             at most max_rounds rounds; human feedback buys a fresh budget

  every agent call appends to jobs/007/usage.jsonl:
    { role, model, tokens_in, tokens_out, cost_usd, steps, tool_calls, ok }
  bin/job sync rolls that into job.json → the dashboard reads it
```

---

## 3. Who decides what

| Decision | Made by | Written to | Can an agent overrule it? |
|---|---|---|---|
| Is this worth building, and at what scope | intake (model) | `intake.md`, commented on the issue | — |
| Which reviewers, on which models | `bin/route` (script) | `job.json agents` | no |
| What exactly to build | spec-writer (model) | `spec.md` | no, intake's Scope binds it |
| Does it build, lint and pass tests | `bin/gate` (script) | `round-N/checks.md` | **no — this is the only verdict of fact** |
| Did it touch a protected path | `bin/gate` (script) | `round-N/checks.md` | no |
| Is the code good | reviewers (models) | `round-N/review-*.md` | — |
| Does it merge without a human | approver (model) | `decision.md` | — |
| Does the merged base branch meet the spec | qa (model) | `qa.md`, `qa/` | no, `bin/job` checks the commit it tested |
| Is the state change legal | `bin/job` (script) | `job.json` | no, it refuses |
| Which model runs an agent | `models.json` (config) | — | no, prompts carry no model |

**The rule the whole design rests on:** scripts decide facts and own state,
models decide judgment. A model can be wrong and the factory still cannot
merge a branch that fails its checks, rewrite its own reviewer's prompt, or
skip a stage.
