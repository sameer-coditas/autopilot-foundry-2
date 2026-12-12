# Autopilot Foundry 2

A software factory that works through a file. Put an issue in
`factory/issues.md`, run `/factory run`, and agents on open-weight models decide
whether it's worth building, write a spec, build it, test it with your own
checks, review it, and open a pull request that closes the issue. The approver
merges what it's sure of and hands you the rest. After a merge, QA runs the base
branch, checks every acceptance criterion in a real browser, and only then marks
the issue done; what fails comes back as a new issue with screenshots and logs.

Built on the structure of
[ZazenCodes' software factory v2](https://github.com/zazencodes/zazencodes-season-3/tree/main/src/software-factory-claude-code-v2),
with four things changed: **the queue is a file, not GitHub issues**; **every
model is configurable and open-weight**; **the dashboard reports tokens, cost
and tests**; and **the factory's own prompts are protected from the jobs it runs**.

## What's different from the reference factory

| | Reference v2 | Autopilot Foundry 2 |
|---|---|---|
| Queue | GitHub issues labeled `factory` | `factory/issues.md`, `status: queued` |
| Trust boundary | GitHub triage access to label | commit access to the repo |
| Models | Claude, fixed in each agent's frontmatter | `factory/models.json`, open weights on OpenRouter |
| Runner | Claude Code subagents | `factory/bin/agent` → opencode |
| Cost | scraped from Claude Code transcripts | `usage.jsonl`, written by our own runner |
| Dashboard | stage board, cost per job | stage board, **tokens + cost + tests per issue, analytics header** |
| Protected paths | `checks.sh`, `config.json` | those plus **`agents/*` and `bin/*`** |
| Pull requests | GitHub | GitHub, unchanged |

Everything else — the stage machine, the gate, the file-per-step protocol, the
first-line verdicts, the round budget, the escalation rules — is the reference
design, because it is good.

## Using it: the whole flow

Fork the problem repo on GitHub, clone it, and work inside the fork. Everything
below happens there.

### 1. Install

```bash
unset GH_TOKEN GITHUB_TOKEN
cd <your-fork>
gh api repos/sameer-coditas/autopilot-foundry-2/contents/install.sh \
  -H "Accept: application/vnd.github.raw" | bash
git add -A && git commit -m "Install the software factory" && git push
```

`gh`, not `curl`: the factory repo is private, so `raw.githubusercontent.com`
returns 404 without auth. `gh` is already authenticated.

The installer preflights your tools, copies the factory in, gitignores what it
writes at runtime, works out your repo's real test/lint/build commands and
**proves they pass** before it finishes. Commit it: every job branches from
`origin/<base_branch>`, so the factory has to be there.

Prefer an agent to do it? Open opencode in the fork and paste:

```text
Install this software factory in this project from the reference repository:

https://github.com/sameer-coditas/autopilot-foundry-2
```

It reads [`INSTALL.md`](INSTALL.md) and also tailors the reviewers to your
stack.

### 2. Build the queue

```
/factory-plan
```

The planner reads the problem statement and writes 3–8 scoped issues into
`factory/issues.md`. **Read them and edit them** — it is a starting point, not
a decision.

```bash
factory/bin/issues list
```

### 3. Run

```bash
factory/bin/run --plan     # what it would do
factory/bin/run            # go, 3 jobs at a time
```

`/factory run` in opencode does the same. The script costs nothing to run: the
orchestrator is Python, not a model.

### 4. Watch

```bash
cd factory && python3 -m http.server     # http://localhost:8000/dashboard.html
factory/bin/job summary                  # tokens, cost, tests per job
```

### 5. Decide

A job at `needs-human` has its question in `factory/jobs/<id>/decision.md`.
Merge its PR to approve, or:

```bash
factory/bin/job feedback 4 <<'EOF'       # send it back, fresh round budget
Use a dataclass instead of a dict.
EOF
factory/bin/job reject 4 <<'EOF'         # drop it
Out of scope for today.
EOF
```

**Full step-by-step runbook, including prerequisites and troubleshooting:**
[Factory Runbook](https://claude.ai/artifact/Xzs7iN5gsXNPrXBeEtK9TN).

## Requirements

`python3` 3.10+, [`opencode`](https://opencode.ai) 1.19.6+, and an
authenticated [`gh`](https://cli.github.com/) that can push — **including
`gh auth setup-git`**, so `git push` works and not just `gh`. The default model
is the buildathon's hosted `qwen3-coder-next`, which needs the team token in
`.env` (below). Without one, `--profile free` runs on opencode's own free tier:
no API key and no credits.

## The API key

`factory/bin/agent` reads `<repo>/.env` on every call, so you set the key once:

```bash
cp .env.example .env
# every one of these is optional — with none of them the factory runs free
# BUILDATHON_API_KEY=llm_...        switches to the buildathon endpoint (therix)
# OPENROUTER_API_KEY=sk-or-v1-...   switches to OpenRouter
# FACTORY_PROFILE=free              names a profile outright, whatever keys are set
# FACTORY_FLOOR_TOKEN=...           the big screen's token (see Factory Floor below)
```

**The default costs nothing and needs no key.** Every role runs on opencode's
free tier, spread across families on purpose: the reconciler never shares a
family with the reviewers it rules between, the approver never shares one with
the builder whose work it signs off, and QA runs a vision model so it can read
the screenshots it takes. `factory/bin/agent --models` prints the whole set.

**A key in the environment chooses a different set, and says so.** With
`BUILDATHON_API_KEY` set, every role runs on `qwen3-coder-next` behind the
organizers' endpoint at `tokens.therixai.com` — the `therix` profile — and each
call prints which profile it picked, so it is never a silent switch. With
`OPENROUTER_API_KEY`, the `openrouter` profile. `FACTORY_PROFILE` names one
outright and beats both, and `--profile` on the command line beats everything.
When a therix call fails twice the role's fallback runs on the free tier, so a
dead endpoint degrades instead of stopping the job. That
endpoint is shared and slow (about 12–15 tokens a second), so `config.json`
runs one job at a time, runs reviewers one after another
(`reviewers_in_parallel: false`) and gives each stage a longer deadline.

Switch the whole model set with one flag:

```bash
factory/bin/run --profile free         # opencode's free tier only, no key
factory/bin/run --profile openrouter   # OpenRouter, needs OPENROUTER_API_KEY
```

Anything already exported wins over the file, so you can override a single call
without editing anything:

```bash
BUILDATHON_API_KEY=llm_other-token factory/bin/agent intake 001-add-csv-export
```

Two things worth knowing:

- **The key is never written to disk.** `bin/agent` regenerates an opencode
  config on every call, and writes opencode's `{env:BUILDATHON_API_KEY}`
  placeholder into it, passing the real value only in the subprocess
  environment. `.env` and `.factory-runtime/` are both gitignored.
- **The variable name is config, not code.** It comes from
  `provider.api_key_env` in `factory/models.json`. Point the factory at a
  different gateway by changing `base_url` and `api_key_env` there; the check,
  the error message and the placeholder all follow.

If the key is missing, the run stops before spending anything:

```
agent: BUILDATHON_API_KEY is not set. Put it in /your/repo/.env as
  BUILDATHON_API_KEY=<your key>
or export it in your shell (see .env.example), or switch profile
with --profile free.
```

## The queue

`factory/issues.md` is the whole queue. One block per issue:

```markdown
## [4] Add CSV export to the reports page
status: queued
author: sameer
created: 2026-12-11

Let people download the report they're looking at as a CSV. Same columns and
order as the table on screen, filename from the report title.
```

`status` is `queued` (run it), `needs-info` (waiting on the author),
`needs-human` (waiting on you), `qa-failed` (merged, but QA filed a fix),
`done` (merged and QA passed), or `rejected`. An issue QA files carries
`fixes: <n>`, the issue whose criteria failed. The factory writes the
status and its own comments back into this file; you write the issues. Because
it lives in the repo, adding work takes commit access — that is the trust
boundary that GitHub's label permissions provided in the reference.

Issue text never reaches an agent as a prompt. It is quoted into
`jobs/<id>/issue.md` under a header telling the agent it is data, and only the
author's and the factory's comments are included.

## When the brief is a PDF

`factory/bin/problem` turns whatever the problem statement arrived as into text
the planner can read, before any model is called:

```bash
factory/bin/problem find                 # the brief: root, then docs/ — see below
factory/bin/problem text brief.pdf       # → factory/problem.md, and prints that path
factory/bin/problem check brief.pdf      # which extractor, and the first lines it got
factory/bin/agent planner bootstrap -- "Repo: $(pwd). Problem statement: factory/problem.md. ..."
```

`find` looks where briefs are actually kept: `PROBLEM.md`, `CHALLENGE.md`,
`BRIEF.md` and the like, or any `.pdf`, in the repo root and then in `docs/`,
`doc/`, `documents/` or `.github/`. `README.md` is only a fallback, and when it
names a PDF that exists (*"the features are described in
`docs/change-requests.pdf`"*) that PDF is used instead — a signpost handed to
the planner costs a whole call and comes back with invented issues.

It uses `pdftotext -layout` when poppler is installed, then `pypdf` if it is
importable, then a built-in reader that needs nothing at all: stdlib `zlib`,
the PDF text operators, and the `/ToUnicode` tables that a Docs, Word or LaTeX
export uses to map glyphs back to characters. A file that is already text is
passed straight through, so running it is never wrong.

It does not do OCR. A scanned PDF has no text in it, and the script says so
rather than handing the planner an empty brief — OCR it first
(`ocrmypdf in.pdf out.pdf`) or paste the brief into `PROBLEM.md`.

`install.sh --plan` and `/factory-plan` both run it first, so a PDF in the repo
root is all the setup there is.

## Change requests from GitHub issues

The queue stays one file; GitHub is a second way into it. Turn it on in
`factory/config.json`:

```json
"github_issues": {
  "enabled": true,
  "repo": "",
  "label": "factory",
  "mirror": true,
  "close_on_done": true,
  "on_close": "warn"
}
```

`factory/bin/run` then calls `factory/bin/github` before every queue pass, so a
request filed on GitHub is picked up by the same run that is already working:

```
GitHub issue, labelled `factory`
        │  pull   imported as a block in issues.md with `github: <n>`
        ▼         the author's replies copied in after it
factory/issues.md ──→ intake → spec → build → gate → review → approve → merge → QA
        │
        ▼  push   `factory:<status>` label, the factory's comments,
GitHub issue        and a close when the issue reaches done or rejected
```

**The label is the trust boundary.** Anyone on the internet can open an issue;
applying a label needs triage access on the repo, the same permission that
committing to `issues.md` needs. An unlabelled issue is never imported, whoever
opened it, and imported text is quoted as data like any other issue body.

Nothing is stored twice: the mapping is the `github:` field on the local issue,
a copied comment keeps its GitHub timestamp, and a pushed comment carries a
hidden marker. Re-running the sync changes nothing. `factory/bin/github check`
says whether it is configured, logged in and pointed at a repo;
`factory/bin/github sync --dry-run` prints what it would do. With
`enabled: false` every command is a no-op and the factory is file-only, exactly
as before.

## The loop

```
issues.md, status: queued  (written by hand, or imported from a labelled GitHub issue)
        │
        ▼
intake ── NEEDS-INFO → asks the author in issues.md, waits for a reply
        │  REJECT     → says why in issues.md, status: rejected
        ▼ ACCEPT, maybe rescoped; rates risk + surfaces
route (script)    picks reviewer lenses and their models from models.json
        ▼
spec-writer → spec.md
        ▼
builder → commits, pushes, opens a draft PR "Closes #n"
        ▼            ▲
gate (script) ─FAIL──┤  factory/checks.sh; no reviewer runs on a failing build
        ▼ PASS       │
reviewers ─CHANGES───┘  code, + ux & ui on UI changes, + security
        ▼ all PASS
approver ── APPROVE  → sync with main, gate again, gh pr merge
          └─ ESCALATE → PR ready for you, issue status: needs-human
        ▼ merged (by the factory, or by you on GitHub)
qa ── fresh worktree on origin/main, runs the app, checks every criterion
      with Playwright (factory/bin/pw), screenshots + console and server logs
   ├─ PASS    → issue status: done
   ├─ FAIL    → new queued issue "Fix: …" (fixes: n) with steps, screenshots,
   │            logs; issue status: qa-failed until that fix passes QA
   └─ BLOCKED → couldn't run the app; issue status: needs-human
```

A failed QA never blocks the queue: the job waits without holding a slot, and
its fix runs through the whole pipeline like any other issue. When the fix's own
QA passes (it re-checks the original issue's criteria too), both issues move to
`done`. A false failure can be overruled with
`factory/bin/job pass <n> <<< "why"`.

One session orchestrates every job, `concurrency` at a time (**3** by default).
Each job gets its own git worktree and branch. All state lives in
`factory/jobs/`, so if the session dies, `/factory run` picks every job back up.

See [`docs/MINDMAP.md`](docs/MINDMAP.md) for the full pipeline map, rendered at
[`docs/mindmap.svg`](docs/mindmap.svg), and [`INSTALL.md                        instructions for the installing agent
.opencode/command/*.md            /factory, /factory-plan, /factory-status
install.sh                        the same install, as a script
docs/RUNBOOK.md`](docs/RUNBOOK.md) for
running it in front of people.

## Models

Agent prompts carry **no model**. Every assignment lives in
`factory/models.json`, so swapping models is a config edit:

| Agent | Reference used | We use | Why |
|---|---|---|---|
| intake | fable | `qwen/qwen3.8-max-prime` | the hardest judgment, one short call per issue |
| spec-writer | opus | `z-ai/glm-5.4` | reads real code, writes testable criteria |
| builder | opus | `moonshotai/kimi-k2.7-code` | the only long agentic loop; a coding specialist |
| reviewer-code (low risk) | haiku | `qwen/qwen3-30b-a3b-instruct-2507` | cheap read-and-judge |
| reviewer-code (med/high) | sonnet | `z-ai/glm-4.6` | solid mid-tier |
| reviewer-security | opus | `deepseek/deepseek-v4-pro` | deep reasoning, different family from the builder |
| reviewer-ux | sonnet | `z-ai/glm-4.6` | |
| reviewer-ui | haiku | `qwen/qwen3-30b-a3b-instruct-2507` | |
| approver | opus | `qwen/qwen4-max` | final judgment, different family from the builder |
| qa | — | `moonshotai/kimi-k2.7-code` | shell and browser scripting on the merged base branch |

That table is the `openrouter` profile. There, and in `free`, every role has a
fallback model, tried automatically when the primary errors; the default
profile has none.
Prices and ids were verified against the live OpenRouter catalogue on
2026-12-11.

```bash
factory/bin/agent --models                 # the current assignment (buildathon)
factory/bin/agent --models --profile free  # the free-tier set
```

### Step caps are the cost control

Each role has a `steps` cap in `models.json` (builder 20, reviewers 10–12,
intake 12). In an agentic loop input tokens are roughly `steps × context`,
because every step resends the conversation — so the cap, not the prompt
wording, is what decides a call's cost. The caps are also an accuracy choice:
weak models get worse as context grows, so a tight budget with a precise brief
beats a long flail.

## Dashboard

```bash
cd factory && python3 -m http.server
```

Open <http://localhost:8000/dashboard.html>. The board is one card per issue,
with its gate and review chips per round, its risk, **tokens, cost and
tests**. Click a card to read every file the job wrote.

Across the top:

- **Total tokens**, split in/out
- **Total cost**, with calls and tokens per issue
- **Most tokens** — which model burned the most, and what share of the total
- **Most calls** — which model ran most often
- **Tests** — passed / total across all jobs, and how many failed
- **Tokens by model** and **tokens by agent**, as ranked bars

The same numbers on the command line:

```bash
factory/bin/job summary      # per job: tokens, cost, tests, time
factory/bin/job analytics    # factory-wide totals as JSON
```

Cost is the API-equivalent price from `prices_usd_per_mtok` in `models.json`,
summed from each agent call's own usage record — not scraped from another
tool's logs.

## Factory Floor big screen

`factory/bin/run` reports to the buildathon's Factory Floor screen while it
runs: its `pipeline` (the stages, in order) when it starts, a `stage_change`
when a job moves stage, a heartbeat every 60 seconds, and `done` once
the queue is drained (the first `done` is the finish time, so it is never sent
while anything is still queued, held, stuck or waiting on a person). Put the
team's floor token in `.env`; without it nothing is sent:

```bash
# FACTORY_FLOOR_TOKEN=...   the floor token, not the model token
```

The heartbeat reports the stage and what the factory last said, a status
(`working`, `blocked`, `waiting_on_human`), the tests from each job's latest
gate, human interventions (feedback on an escalated job, or a rejection) and
running token totals per model from the jobs' `usage.jsonl`. It runs on a
background thread with a short timeout; a report that fails is logged once and
ignored. Every report also carries the pipeline, and its stage is always one
from that list, because the screen refuses any other. To see a message without
sending it:

```bash
factory/bin/floor heartbeat --print
```

The endpoint and the interval are `floor` in `config.json`.

## The trail: factory-logs/

Every job leaves its trail in the repo it works on. When `job merge` lands a
job (or when a job escalates with a PR, in case a person merges it by hand), it
commits `factory-logs/<job-id>/` to the job's branch, so it reaches the base
branch with the job's own merge. QA runs after a job merges, so its calls
ride along with the next job's merge, which re-renders the earlier jobs'
folders too:

```
factory-logs/004-dark-mode/
  README.md            every agent call: role, model, round, tokens, steps, time, result
  usage.jsonl          the same calls as data
  calls/NNN-<role>.prompt.md   the prompt each call got
  calls/NNN-<role>.reply.md    its model and last reply
  outputs/             what the agents wrote: intake, spec, build, reviews,
                       findings, gate results, decision, feedback, QA
```

Only the work on the problem is logged. Installing the factory, preflight,
selftest and the planner's bootstrap run have no job, so they leave nothing
here. Raw command logs (`*.log`) stay in `factory/jobs/`.

No key reaches it. `factory/bin/trail` scrubs every file on the way in: the
values in `.env`, any secret-named variable in the environment, and anything
shaped like a token (Bearer and Authorization headers, `sk-`, `ghp_`, `gho_`,
`github_pat_`, `llm_`, `ft_`, JWTs, private keys, `SOMETHING_KEY=value`). This
machine's paths become `<repo>` and `~`. Then `trail check` reads the result
again, and if it still finds anything the folder is deleted and nothing is
committed. A failed trail never holds up a merge. `logs` in `config.json` turns
it off or changes the folder and the per-file size cap.

```bash
factory/bin/trail write <job-id> --out /tmp/look   # render one job's trail to look at
factory/bin/trail check factory-logs/              # the same check job merge runs
```

## What's in here

```
.claude/skills/factory/SKILL.md   the orchestrator: queue, concurrency, the pipeline
factory/
  issues.md                       the queue
  config.json                     concurrency, rounds, statuses, protected paths, ports
  models.json                     which model runs each agent, with prices and step caps
  checks.sh                       your repo's checks (bin/detect writes this)
  agents/                         one prompt per role; no models in them
                                  (planner, intake, spec-writer, builder,
                                   4 reviewers, reconciler, approver, qa)
  bin/detect                      works out a repo's checks, deterministically
  bin/bootstrap                   one-shot setup (fork, install, detect, plan)
  bin/run                         the orchestrator: drains the queue, no LLM
  bin/issues                      the only writer of issues.md
  bin/problem                     the brief, PDF or not, as text the planner reads
  bin/github                      GitHub issues in, status and comments back out
  bin/job                         the only writer of job.json; refuses illegal moves; merges;
                                  files QA's bugs as issues
  bin/pw                          pinned Playwright for QA: screenshots, logs, scripts
  bin/agent                       runs one agent on its model; records tokens and cost
  bin/gate                        runs checks.sh in a worktree → round-N/checks.md
  bin/route                       risk + surfaces → the job's reviewers and models
  bin/selftest                    contract tests across prompts, scripts and config
  bin/floor                       reports status to the Factory Floor big screen
  bin/trail                       each job's scrubbed logs and prompts → factory-logs/
  dashboard.html                  the board and the analytics
  skills/                         the house skills: potato, sunset-ui
.opencode/command/                /factory, /factory-plan, /factory-status
.env.example                      the buildathon token (default) and the openrouter key
install.sh                        the installer the one-liner runs
INSTALL.md                        instructions for an installing agent
docs/RUNBOOK.md                   presenting it live: narration and failure modes
docs/MINDMAP.md                   the pipeline, three ways
docs/mindmap.mmd                  the mind map source, paste-ready
docs/mindmap.svg                  the mind map, rendered
```

## Keeping the queue honest

Four things the reference factory had no answer for:

**Stall sweep.** Every running stage has a deadline in `config.json`
`deadlines_min`. An agent that dies without replying would otherwise leave its
job holding a concurrency slot forever. `factory/bin/job sweep` — which
`job queue` runs for you — escalates anything past its deadline and frees the
slot.

```bash
factory/bin/job sweep --dry-run
```

**A ceiling across the whole queue.** `config.json` `budget` caps cost, tokens
and wall-clock for the factory, not for one run. At `halt_at_pct` (80) the queue
stops starting work and says why; past 100% `bin/agent` refuses to call a model
at all, because that is the only place the factory spends anything.

```bash
factory/bin/job budget
```

**Overlap detection.** Two jobs editing the same file don't conflict until they
merge — and then the loser rebases or escalates. Each job records the files its
branch touches, and `job queue` says `overlaps <job> on N file(s)` so you can
merge them one at a time instead of finding out at the end.

```bash
factory/bin/job overlap
```

**Reviewer reconciliation.** The lenses review the same diff independently and
can't see each other, so they repeat and sometimes contradict one another. When
two or more return `CHANGES`, the state machine refuses to send the job back
until a `reconciler` agent has merged their findings into one ordered
`round-N/findings.md` and ruled on the disagreements. The builder reads that
instead of the reviews, so it is never handed two opposite instructions.

## Contract tests

The factory is held together by agreements spanning several files: a prompt
promises a first line and a script parses it; a config names a role and a prompt
file must exist for it. Nothing fails loudly when one side drifts.

```bash
factory/bin/selftest -v    # 26 checks
```

It asserts the job header `bin/agent` builds, the first lines every prompt
promises against the regexes that parse them, that every configured model has a
prompt and every prompt has no model, that each routed model has a price and a
family, that `protected_paths` really covers the prompts and scripts, that every
command `SKILL.md` tells the orchestrator to run exists, and that the budget,
deadlines and reconciliation are wired to something, and that the API key is
read from `.env` without overriding the shell and never written to disk. Run it
after touching any prompt, script or config.

## Guardrails

- Only issues whose status is `queued` run, and `issues.md` is in the repo, so
  adding work takes commit access.
- Issue text reaches agents as quoted data in `issue.md`, never as a prompt.
  Intake, which reads it first, has no shell.
- The gate runs the **main checkout's** `checks.sh` inside the job's worktree, so
  a branch cannot edit the checks it is judged by, and it pins the commit it
  tested so a stale pass cannot be reused.
- `protected_paths` covers `factory/agents/*` and `factory/bin/*`: a job cannot
  rewrite its own reviewer's prompt or the scripts that judge it. The reference
  factory left this open; the gate here fails the branch.
- Only the builder can edit files, and only it can push — enforced in the
  runner's opencode permissions, not only in the prompt. Nobody can merge except
  `factory/bin/job merge`, through `gh pr merge`. The factory never deploys.
- One PR per issue, at most `max_rounds` rounds before a human is asked.
- A stalled stage is swept, not waited on; a spent budget halts the queue.

## Status

**Run for real on 2026-12-11** against a sandbox repo, on opencode's free
models, with no API key and no credits: intake → route → spec → build → gate →
review all worked. The builder produced correct code matching the spec, the gate
passed (2/2 tests) and the code reviewer returned `VERDICT: PASS`. The job cost
**100.5k tokens and $0.00** in about five minutes.

| step | model | steps / cap | tokens |
|---|---|---|---|
| intake | deepseek-v4.1-flash-free | 8 / 12 | 13.3k |
| spec-writer | deepseek-v4.1-flash-free | 4 / 14 | 14.0k |
| builder | deepseek-v4.1-flash-free | 10 / 20 | 16.1k |
| reviewer-code | iceman-free | 5 / 10 | 11.0k |

**Rehearsed against real GitHub on the same day**, on a private repo: the full
path ran end to end and **merged PR #1** — draft PR creation, the review round,
`gh pr merge`, branch cleanup, and the issue flipping to `done`.

```
intake ACCEPT → spec → build round 1 READY → gate
GATE: PASS · reviewing — code · round 1 code:PASS · merged PR #1

job                      issue  stage   round  pr  tokens  cost   tests  time
001-mark-tasks-done-and  #1     merged  1      #1  78.6k   $0.00  7/7    4m
```

Still untested: **`gh repo fork`**, since the rehearsal used a repo that was
already ours. It is one command in `bin/bootstrap`, and the normal flow forks by
hand anyway.

Run the first real issue with `concurrency: 1` and read the PR before you trust
it.
