# Install the software factory

You are a coding agent installing this factory into the user's forked problem
repo. Copy what's generic, work out what's repo-specific, verify it, and report.
Work in the repo's root. Don't clone this repository.

The source is the folder the user pointed you at. On GitHub, read files from
`the repo, with `gh api repos/sameer-coditas/autopilot-foundry-2/contents/<path> -H "Accept: application/vnd.github.raw"``.

You are most likely running inside **opencode**. Nothing here needs Claude Code,
and the installed factory never calls an Anthropic model.

## 0. Check the project

Stop and tell the user if any of these fail:

- It's a git repo with an `origin` on GitHub, and `gh auth status` shows a user
  who can push to it.
- **`git push` works, not just `gh`.** They are different credentials: run
  `git config --get-urlmatch credential.helper https://github.com`. If it is
  empty, tell the user to run `gh auth setup-git`. Without it every job dies at
  the builder's push with `could not read Username for 'https://github.com'`.
- `GH_TOKEN` and `GITHUB_TOKEN` are either unset or valid. An invalid one
  silently shadows a working `gh` login and only fails three stages into a job.
- `opencode --version` is 1.19.6 or later, and `opencode models` lists models
  (its built-in provider is already authenticated, and the factory's defaults
  are its free tier — no API key, no credits).
- `python3 --version` is 3.10 or later. The scripts use only the standard library.
- None of the files in step 1 already exist. If one does, show the user the
  clash and ask before overwriting.

## 1. Copy

Copy these to the same paths in the project, unchanged:

```
factory/agents/planner.md
factory/agents/intake.md
factory/agents/spec-writer.md
factory/agents/builder.md
factory/agents/reviewer-code.md
factory/agents/reviewer-security.md
factory/agents/reviewer-ux.md
factory/agents/reviewer-ui.md
factory/agents/reconciler.md
factory/agents/approver.md
factory/bin/agent
factory/bin/detect
factory/bin/gate
factory/bin/issues
factory/bin/job
factory/bin/route
factory/bin/run
factory/bin/selftest
factory/config.json
factory/models.json
factory/checks.sh
factory/dashboard.html
factory/issues.md
.opencode/command/factory.md
.opencode/command/factory-plan.md
.opencode/command/factory-status.md
.env.example
```

There is a script that does exactly this and nothing else. Prefer it; it is
the same file list, and it cannot mistype a path:

```bash
gh api repos/sameer-coditas/autopilot-foundry-2/contents/install.sh -H "Accept: application/vnd.github.raw" | bash
```

It copies the files, appends the runtime paths to `.gitignore`, sets
`base_branch`, and runs step 2's first item for you. If you run it, skip to
step 2's remaining items.

Doing it by hand instead:

```bash
REPO=sameer-coditas/autopilot-foundry-2
for f in <the paths above>; do
  mkdir -p "$(dirname "$f")" && gh api "repos/$REPO/contents/$f" -H "Accept: application/vnd.github.raw" > "$f"
done
chmod +x factory/bin/* factory/checks.sh
```

Don't copy `README.md`, `INSTALL.md`, `docs/`, `install.sh` or
`factory/bin/bootstrap`. They describe the factory, not the user's project.
`.claude/skills/factory/SKILL.md` is optional: copy it only if the user also
wants to drive the pipeline from Claude Code.

## 2. Adapt

**`factory/checks.sh`.** Don't write this by hand first. Run:

```bash
factory/bin/detect . --verify
```

It reads the repo's own manifests — `package.json` scripts, `pyproject.toml`,
`go.mod`, `Cargo.toml`, `pom.xml`, `Makefile` — writes the install, lint,
typecheck, test and build commands it finds, and then *runs them* to prove they
pass on the base branch. It skips any step whose tool isn't installed rather
than leaving a command that exits 127.

If it exits non-zero, **stop and fix it before anything else.** The gate runs
this script for every job, so until it passes on a clean base branch no job can
ever merge. Either the detected commands are wrong (edit `checks.sh`) or the
repo's own tests are red (tell the user). Keep `set -euo pipefail`. The script
must be non-interactive, must not rewrite files (no `--fix`, no snapshot
updates), and must exit non-zero on any failure.

**`factory/config.json`.**

- `base_branch`: the branch the fork's work starts from.
- `merge_method`: `merge`, `squash` or `rebase`, one the repo allows
  (`gh api repos/{owner}/{repo} --jq '{allow_merge_commit, allow_squash_merge, allow_rebase_merge}'`).
- `concurrency`: leave at 3 unless the user asks. Start at 1 if they want to
  read every PR.
- `protected_paths`: keep every entry. They stop a job rewriting the factory's
  own prompts, scripts and config — the gate fails any branch that touches one.
  Add a path only when no job should ever change it, and **don't add the
  project's tests**: features legitimately change fixtures, and a protected test
  blocks the job with no way through. The code reviewer catches weakened tests
  instead.
- `deadlines_min` and `budget`: raise them if the project's checks are slow or
  the event is long. A stalled stage is swept past its deadline; a spent budget
  halts the queue.
- `ports`: move `base` if the project already uses 5100–5199.

**`factory/models.json`.** Every model assignment lives here; the agent prompts
carry none. The default is the buildathon's hosted `qwen3-coder-next`, which
needs the team token as `BUILDATHON_API_KEY` in `.env` (copy `.env.example`).
Every role runs on it and there is no fallback model. Without a token,
run with `--profile free` (opencode's free tier, no key). Change it only if the
user asks. If they want a paid provider, `profiles.openrouter` is ready and
needs `OPENROUTER_API_KEY` in `.env`.

Leave `steps` alone unless a job is genuinely running out of them. Input tokens
are roughly steps × context, so the caps are the factory's main cost control.

**Agents.** The checklists are general on purpose. Tailor them to the stack
without changing their structure, file names, first-line formats or one-line
replies:

- `reviewer-security.md`: this project's hot spots (its auth, its data access,
  where user input meets queries, shells or HTML).
- `reviewer-ui.md`: where the design tokens, theme and shared components live.
- `reviewer-ux.md`: the kinds of users the app has.
- `approver.md`: what a human must always see in this project, added to the
  ESCALATE list.
- `intake.md` and `planner.md`: one line each saying what the project is for, so
  they can tell what belongs.

**`AGENTS.md`** (or `CLAUDE.md`, whichever the project uses; create `AGENTS.md`
if neither exists). Every agent reads it. Make sure it says:

- how to set up a fresh checkout (dependencies, env files to copy);
- how to start the dev server on a given port, if there is one;
- the validation commands, matching `factory/checks.sh`.

Then add:

```markdown
## Software factory

`factory/bin/run` builds every `queued` issue in `factory/issues.md` through
intake → spec → build → gate → review → approve, one PR per issue. State is in
`factory/jobs/` (gitignored); `factory/bin/job` is its only writer. Checks:
`factory/checks.sh`. Dashboard: `cd factory && python3 -m http.server`, then
open http://localhost:8000/dashboard.html.

Each job works in its own git worktree, a full checkout at `.worktrees/<job-id>`
(gitignored). A tool run from the repo root that doesn't read `.gitignore` sees
those copies too; exclude `.worktrees/` in its config. The factory itself never
runs checks from the root: the gate runs them in the job's worktree, and
`detect --verify` in a clean checkout of HEAD.
```

**`.gitignore`.** Append these, if `install.sh` hasn't already:

```gitignore
/factory/jobs/
/.worktrees/
/.factory-runtime/
/.opencode/agent/
/factory/.issues.lock
.env
__pycache__/
*.pyc
node_modules/
```

`factory/jobs/` is runtime state local to this machine. `.worktrees/` holds a
full checkout per job. `.opencode/agent/` is regenerated from `factory/agents/`
on every call. Everything else you copied belongs in the repo and gets
committed.

**The queue.** Don't write `factory/issues.md` yourself. Run the planner, which
reads the problem statement and the code and splits it into 3–8 scoped issues:

```bash
factory/bin/agent planner bootstrap -- Repo: $(pwd). Problem statement: PROBLEM.md. Author: $(git config user.name). Date: $(date +%F). Write $(pwd)/factory/issues.md.
```

Find the problem statement first: `PROBLEM.md`, `PROBLEM_STATEMENT.md`,
`CHALLENGE.md`, `TASK.md` or `REQUIREMENTS.md` in the root, falling back to
`README.md`. In opencode the user can do this with `/factory-plan` instead.

## 3. Verify

1. `bash factory/checks.sh` exits 0, in the project root, on the base branch.
   If it fails there, the factory can never pass a job.
2. `factory/bin/selftest` prints `26/26 contract checks passed`. It asserts the
   agreements between the prompts, the scripts and the config — a drift here is
   silent otherwise.
3. `factory/bin/issues check` reports 0 problems.
4. `factory/bin/job queue` runs without an error and lists the queued issues.
5. `python3 -m json.tool factory/config.json` and the same for `models.json`.
6. `opencode debug config` lists `/factory`, `/factory-plan` and
   `/factory-status`.
7. Each file in `factory/agents/` has only `name` and `description` in its
   frontmatter and **no `model:`** — models belong in `models.json`.
8. `git check-ignore factory/jobs/x .worktrees/x` prints both, and
   `git status --porcelain --untracked-files=all` lists everything from step 1
   as committable.

## 4. Hand over

Stay on the branch the user is on: don't create or check out another. Commit the
install there with a one-line message and show the user the diff. Ask before
pushing: the factory branches every job from `origin/<base_branch>`, so the
install must be on that branch there before the first run.

Then tell the user, in a few lines:

- Read `factory/issues.md` and edit it. The planner's split is a starting point,
  not a decision; intake judges every issue again before any code is written.
- `/factory run` in opencode, or `factory/bin/run` from the shell, which costs
  nothing at all — the orchestrator is a script, not a model.
- Every job ends as a PR. The approver merges what it approves; the rest wait at
  `needs-human`. Approve one by merging it on GitHub, or send it back with
  `factory/bin/job feedback <issue>`.
- A merged PR is QA'd on the base branch in a browser before its issue is `done`.
  A failure becomes a new queued issue with steps, screenshots and logs. QA
  installs Playwright into `.factory-runtime/` on first use, so it needs node and
  npm with network access the first time.
- `cd factory && python3 -m http.server` for the board, which shows tokens, cost
  and tests per issue.
- To start carefully, set `concurrency` to 1 in `factory/config.json` and read
  every PR until they trust it.
