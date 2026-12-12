# Runbook: presenting the factory

Everything you type, in order, plus what to say and what to do when it breaks.

---

## Tonight

In order. The first one is a blocker for everything else.

**1. Publish the factory.** The install one-liner fetches from GitHub, so the
factory has to be there. Until it is, `curl` returns 404.

```bash
cd autopilot-foundry-2
git init && git add -A && git commit -m "Autopilot Foundry 2"
gh repo create autopilot-foundry-2 --private --source=. --push
```

If you publish under a different name or account, update the URL in
`install.sh`, `INSTALL.md` and `README.md` to match. Then prove it resolves:

```bash
curl -fsSL https://raw.githubusercontent.com/<you>/autopilot-foundry-2/main/install.sh | head -3
```

**2. Fix the two credential traps on your own machine.**

```bash
unset GH_TOKEN GITHUB_TOKEN        # an invalid one shadows your real gh login
gh auth setup-git                  # so `git push` works, not just `gh`
```

Check both actually took:

```bash
gh auth status                                                   # "Logged in ... (keyring)"
printf 'protocol=https\nhost=github.com\n\n' | git credential fill | grep -c password
```

If `GH_TOKEN` comes from your shell profile, comment it out — it will come back
in every new terminal, including the one you demo from.

**3. Dry-run the whole thing on a throwaway.** Twenty minutes, and it is the
only way to find tomorrow's surprise today.

```bash
gh repo create factory-dryrun --private --add-readme --clone
cd factory-dryrun
# add a tiny project and a PROBLEM.md, commit, push
curl -fsSL https://raw.githubusercontent.com/<you>/autopilot-foundry-2/main/install.sh | bash -s -- --plan
git add -A && git commit -m "Install the factory" && git push
factory/bin/run
```

Expect: issues planned, a PR opened and merged, `factory/bin/job summary`
showing tokens and $0.00. Delete the repo afterwards in the web UI.

**4. Test `gh repo fork` once.** It is the last untested command. Fork any
small public repo, confirm it lands, delete it.

**5. Decide your fallback.** If the network or the model provider is down, the
demo is the dashboard plus artefacts from a run you did earlier. Keep a
finished `factory/jobs/` directory somewhere safe and know how to serve the
dashboard against it.

---

## On the day

### 1. Fork and clone (you, by hand)

Fork the problem repo on GitHub, then:

```bash
unset GH_TOKEN GITHUB_TOKEN
git clone https://github.com/<you>/<problem-repo> && cd <problem-repo>
```

### 2. Install the factory into it (one command, ~30 seconds)

```bash
curl -fsSL https://raw.githubusercontent.com/<you>/autopilot-foundry-2/main/install.sh | bash
```

Seven steps. **`[0/6] preflight`** checks the things that otherwise fail minutes
into a job: opencode, `gh` auth, and whether `git push` can actually
authenticate. The one to talk over is **`[4/6] working out this repo's checks`** —
that is `bin/detect`, reading the repo's own manifests. No model, no cost, no
guessing. It writes `checks.sh` and *proves it passes on the base branch*,
because the gate runs it for every job and nothing merges until it does. If it
fails, it is telling you the truth: fix `factory/checks.sh` and re-run.

Everything now lives in the fork — the agents, the scripts, the queue and the
opencode commands. Nothing outside it is needed again.

Then commit it, because every job branches from `origin/<base>`:

```bash
git add -A && git commit -m "Install the software factory" && git push
```

### 3. Plan the issues, in opencode

```bash
opencode
```

```
/factory-plan
```

The planner reads the problem statement and the code and writes
`factory/issues.md` as 3–8 scoped issues.

### 4. Read the queue and edit it (~2 minutes, and do this on camera)

```bash
factory/bin/issues list
```

Open `factory/issues.md` and change something — drop an issue, tighten a title,
reorder. **This is a good moment to make a point:** the queue is a file in the
repo, so adding work takes commit access. That is the trust boundary, and it is
the same guarantee GitHub's label permissions give the factory this is built on.

### 5. Dry run

```bash
factory/bin/run --plan
```

Shows what it would start, what it would hold, and why. Nothing happens.

### 6. Start the dashboard, in a second terminal

```bash
cd factory && python3 -m http.server
```

Open <http://localhost:8000/dashboard.html> and leave it on the projector.

### 7. Run it

First check the big screen will hear from it. Put the floor token in `.env` as
`FACTORY_FLOOR_TOKEN` (the floor token, not the model token), then:

```bash
factory/bin/floor heartbeat --print     # what the screen will get
```

The run sends its pipeline, a stage change when a job moves, a heartbeat a
minute and `done` at the end. A tile
that goes red (STALLED) means three minutes with no report: is `run` still
going, and does its output show `floor: ... not sent`?

In opencode:

```
/factory run
```

or straight from the shell, which costs nothing at all:

```bash
factory/bin/run
```

Three jobs at a time. Each prints one line per transition. Let the board do the
talking.

### 8. While it runs, narrate

Pick from these; do not read them all.

- **The split.** Scripts own facts and state, models own judgment. `bin/gate`
  decides whether it works; a model never overrules it.
- **The gate has teeth.** It runs the *main checkout's* `checks.sh` inside the
  job's worktree, so a branch cannot edit the checks it is judged by, and it
  pins the commit it tested so a stale pass cannot be reused.
- **Self-modification is blocked.** Show `protected_paths`. A job that rewrites
  its own reviewer's prompt fails the gate. The factory this is based on left
  that open.
- **Cost.** Point at the analytics header: total tokens, which model burned the
  most, tests passed. Then say the number — the models are opencode's free
  tier, so the bill is zero.
- **Step caps.** `models.json` caps the agentic loop per role. Input tokens are
  roughly steps × context and opencode's base context is ~11k per step, so the
  cap is the cost control, not the prompt wording.
- **Reconciliation.** If two lenses disagree, the state machine *refuses* to
  send the job back until a reconciler has merged their findings. The builder is
  never handed two opposite instructions.

### 9. Land it

When a job reaches `needs-human`, open its PR and merge it live — that is the
approval. Or give feedback and watch another round start:

```bash
factory/bin/job feedback <issue> <<'FEEDBACK'
Use a dataclass for the task instead of a dict.
FEEDBACK
factory/bin/run
```

Either way the job's `factory-logs/<job-id>/` folder lands with it: every
agent call's prompt, reply, model and tokens, with keys scrubbed. That folder
and the git history are what the judges read.

### 10. Close with the numbers

```
/factory-status
```

or:

```bash
factory/bin/job summary
factory/bin/job analytics
```

---

## The two that will bite you

### `git push` is not the same as `gh` being logged in

`gh auth status` can say you are logged in while `git push` still fails with
`could not read Username for 'https://github.com'`. They use different
credentials: `gh` has its own, git needs a credential helper pointed at it.
The builder pushes its branch, so without this **every job dies at the push**.

```bash
gh auth setup-git     # once, globally — do this tonight
```

Found during the rehearsal, on a machine where `gh` was perfectly healthy.

### An invalid `GH_TOKEN` shadows a working `gh` login

An invalid `GH_TOKEN` in your environment **shadows a perfectly good `gh`
login**, and `gh` only complains when the builder tries to open its pull
request — three stages into a job, several minutes in. This is live on your
machine right now.

```bash
unset GH_TOKEN GITHUB_TOKEN
```

`bin/bootstrap` runs a preflight that catches it before anything else happens.
`bin/run` does not: if you skip bootstrap, unset it yourself.

---

## When something breaks, live

| What you see | What it means | What to do |
|---|---|---|
| `detect: checks.sh exited 1` | The repo's own checks fail on a clean base branch | Fix `factory/checks.sh`. Say so out loud — the factory refusing to start on a red base branch *is* the feature |
| A job sits in one stage | An agent died without replying | `factory/bin/job sweep` frees the slot and escalates it. `queue` does this for you |
| `halt budget` | The queue hit the ceiling in `config.json` | Raise `budget.max_usd`, or let what is running finish |
| `overlaps <job> on N file(s)` | Two branches touch the same files | Fine. Merge them one at a time; the second rebases |
| A model errors twice | The call failed after its retries (and its fallback, on a profile that has one) | Check `factory/jobs/<id>/usage.jsonl` for the real message. Switch profile: `factory/bin/run --profile free` (opencode free tier) or `--profile openrouter` |
| Everything is slow | Free models are slow and sometimes rate-limited | Drop `concurrency` to 1, or run one issue: `factory/bin/run <n>` |

**If the whole run dies:** state is in files. `factory/bin/run` again picks every
job up from its stage. Say that out loud; resumability is a feature worth
showing.

---

## What to admit if asked

Be straight about this; it is more convincing than a clean story.

- The **PR and merge stages are the least exercised.** They are inherited from
  the reference factory. Everything up to the pull request has been run for
  real; the PR path has only been rehearsed.
- The **planner's queue is a starting point.** You read it and edit it before
  running. It is not meant to be trusted blind, which is why intake judges every
  issue again before a line of code is written.
- **Free models are weaker.** The design answer is that the deterministic parts
  do not care: the gate, the state machine and the tamper checks are code, so a
  weak model can be wrong without the factory merging something broken.
