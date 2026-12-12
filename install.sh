#!/usr/bin/env bash
# Install the software factory into the repo you are standing in.
#
#   cd my-forked-repo
#   gh api repos/OWNER/REPO/contents/install.sh -H "Accept: application/vnd.github.raw" | bash
#
# (`gh`, not `curl`: the factory repo is private, so raw.githubusercontent.com
#  404s for an unauthenticated fetch. `gh` is already authenticated.)
#
# Options (after `| bash -s --`, or directly when running the file):
#   --plan            also run the planner: problem statement -> factory/issues.md
#   --problem <path>  which file is the problem statement, .pdf or text
#                     (default: auto-detect, including a PDF in the repo root)
#
# From a local checkout of the factory instead of the network:
#   FACTORY_SRC=/path/to/autopilot-foundry-2 bash install.sh
#
# It never commits, never pushes, and never edits your source files. Re-running
# it is safe: it overwrites the factory's own files and leaves everything else.
set -euo pipefail

FACTORY_REPO="${FACTORY_REPO:-sameer-coditas/autopilot-foundry-2}"
SRC="${FACTORY_SRC:-}"
DO_PLAN=0
PROBLEM=""

while [ $# -gt 0 ]; do
  case "$1" in
    --plan) DO_PLAN=1; shift ;;
    --problem) PROBLEM="${2:-}"; shift 2 ;;
    -h|--help) sed -n '2,14p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
    *) printf 'install: unknown option %s\n' "$1" >&2; exit 1 ;;
  esac
done

FILES=(
  factory/agents/planner.md factory/agents/intake.md factory/agents/spec-writer.md
  factory/agents/builder.md factory/agents/reviewer-code.md
  factory/agents/reviewer-security.md factory/agents/reviewer-ux.md
  factory/agents/reviewer-ui.md factory/agents/reconciler.md factory/agents/approver.md
  factory/agents/qa.md
  factory/bin/agent factory/bin/detect factory/bin/gate factory/bin/issues
  factory/bin/github factory/bin/job factory/bin/problem factory/bin/pw
  factory/bin/route factory/bin/run factory/bin/selftest factory/bin/floor
  factory/bin/trail
  factory/config.json factory/models.json factory/checks.sh
  factory/dashboard.html factory/issues.md
  .opencode/command/factory.md .opencode/command/factory-plan.md
  .opencode/command/factory-status.md
  .github/workflows/factory-checks.yml
  .env.example
)

# What the factory and its checks create while running. Without these they end
# up in the jobs' own pull requests.
IGNORES=(
  "/factory/jobs/" "/.worktrees/" "/.factory-runtime/" "/.opencode/agent/"
  "/factory/.issues.lock" ".env" "__pycache__/" "*.pyc" ".DS_Store"
  "node_modules/" ".venv/"
)
# `.opencode/skill/` is deliberately NOT ignored. The house skills are committed
# so anyone cloning the fork gets them. Both this factory and the problem repos
# are Coditas-only; if that ever stops being true, ignore it again.

say()  { printf '  %s\n' "$*"; }
bad()  { printf '  FAIL %s\n' "$*" >&2; FAILED=1; }
die()  { printf '\ninstall: %s\n' "$*" >&2; exit 1; }

# ---- 0. preflight ----------------------------------------------------------
# These are the failures that otherwise surface minutes into a job, as an error
# that looks nothing like its cause.

echo
echo "[0/6] preflight"
FAILED=0

[ -d .git ] || die "run this from the root of a git checkout"

command -v python3 >/dev/null || bad "python3 is not installed"
command -v git >/dev/null || bad "git is not installed"

if command -v opencode >/dev/null; then
  say "ok   opencode $(opencode --version 2>/dev/null | head -1)"
else
  bad "opencode is not installed: https://opencode.ai"
fi

# Whatever this repo needs to build. Missing tools are a warning, not a refusal:
# only checks.sh passing decides, and it is run in step 4.
if [ -f package.json ]; then
  node -v >/dev/null 2>&1 && say "ok   node $(node -v)" || bad "node is not installed (the repo has a package.json)"
  if grep -q '"packageManager": *"pnpm' package.json 2>/dev/null || [ -f pnpm-lock.yaml ]; then
    command -v pnpm >/dev/null && say "ok   pnpm $(pnpm -v 2>/dev/null)" || bad "pnpm is not installed: npm i -g pnpm"
  fi
  # @coditas-ai packages come from a private registry, set up in two places
  # (npm.therixai.com/agents.md): the registry line belongs to the project and is
  # committed; the token belongs to you and never is. This reads neither token.
  if grep -rqs '"@coditas-ai/' package.json apps/*/package.json packages/*/package.json 2>/dev/null; then
    if grep -qs '@coditas-ai:registry' .npmrc 2>/dev/null; then
      say "ok   .npmrc points @coditas-ai at the private registry"
    else
      bad "the repo depends on @coditas-ai packages but its .npmrc has no registry line. Add and commit:
         @coditas-ai:registry=https://npm.therixai.com/"
    fi
    if grep -qs 'npm.therixai.com/:_authToken' "$HOME/.npmrc" 2>/dev/null; then
      say "ok   ~/.npmrc carries a registry token"
    else
      bad "~/.npmrc has no npm.therixai.com token, so installing @coditas-ai packages fails.
         Get yours from the setup guide at npm.therixai.com. It goes in ~/.npmrc only — never in the repo."
    fi
  fi
fi
# The ux and ui reviewers look at rendered pages with it. Missing is survivable
# — they fall back to reading the code — but on a UI-heavy repo it is worth having.
if [ -f package.json ] && ! command -v agent-browser >/dev/null 2>&1; then
  say "note agent-browser is not installed, so the ux and ui reviewers will read the"
  say "      code instead of looking at pages. Install it with: npm i -g agent-browser"
fi

# QA drives the merged app with Playwright, which factory/bin/pw installs into
# .factory-runtime/ on first use. That first install needs npm and the network.
if [ -f package.json ] && command -v npm >/dev/null 2>&1; then
  say "ok   QA will install Playwright on its first run (factory/bin/pw check to do it now)"
elif [ -f package.json ]; then
  say "note npm is missing, so QA cannot drive a browser and will report BLOCKED"
fi

for f in docker-compose.yml docker-compose.yaml compose.yml compose.yaml; do
  [ -f "$f" ] || continue
  if docker info >/dev/null 2>&1; then say "ok   docker is running ($f)"
  else bad "$f is here but docker is not running; the tests that need it will fail"; fi
  break
done

if ! command -v gh >/dev/null; then
  bad "gh is not installed: https://cli.github.com"
elif gh auth status >/dev/null 2>&1; then
  say "ok   gh: $(gh auth status 2>&1 | grep -m1 'Logged in' | sed 's/^ *//')"
elif [ -n "${GH_TOKEN:-}${GITHUB_TOKEN:-}" ] && \
     env -u GH_TOKEN -u GITHUB_TOKEN gh auth status >/dev/null 2>&1; then
  bad "GH_TOKEN/GITHUB_TOKEN holds an invalid token and is shadowing your real gh
       login. Run: unset GH_TOKEN GITHUB_TOKEN
       (Without this, pull requests fail three stages into every job.)"
else
  bad "gh is not authenticated: run \`gh auth login\`"
fi

# `gh` being logged in does not make `git push` work: they use different
# credentials. The builder pushes its own branch, so this is not optional.
# Ask git for the credential rather than just checking that a helper is
# configured: a helper that resolves nothing still fails the push, and a
# configuration-only check would wave it through.
if printf 'protocol=https\nhost=github.com\n\n' \
     | git credential fill 2>/dev/null | grep -q '^password='; then
  say "ok   git can authenticate to github.com"
else
  bad "git cannot get a credential for github.com, so \`git push\` will fail even
       though gh is logged in — they use different credentials.
       Run: gh auth setup-git"
fi

[ "$FAILED" -eq 0 ] || die "fix the above, then re-run"

# ---- 1. copy ---------------------------------------------------------------

echo
echo "[1/6] copying the factory in"
# Over the network: ONE authenticated tarball, not 27 requests. The factory repo
# is private, so raw.githubusercontent.com is not an option.
if [ -z "$SRC" ]; then
  TMP="$(mktemp -d)"
  trap 'rm -rf "$TMP"' EXIT
  gh api "repos/$FACTORY_REPO/tarball" > "$TMP/f.tgz" 2>/dev/null \
    || die "could not read $FACTORY_REPO. Check \`gh auth status\` and that you can see that repo."
  tar -xzf "$TMP/f.tgz" -C "$TMP" || die "could not unpack the factory archive"
  SRC="$(find "$TMP" -maxdepth 1 -type d -name '*-*' | head -1)"
  [ -d "$SRC/factory" ] || die "$FACTORY_REPO does not look like the factory"
fi
# The queue is this repo's own data and the factory cannot regenerate it, so a
# re-install never overwrites it. Everything else — models.json included — comes
# from the factory repo, which is the single source of truth: tune step caps
# there and re-install, never by editing the installed copy.
KEEP=(factory/issues.md)
for f in "${FILES[@]}"; do
  [ -f "$SRC/$f" ] || die "missing from the factory: $f"
  skip=
  for k in "${KEEP[@]}"; do [ "$f" = "$k" ] && [ -f "$f" ] && skip=1; done
  [ -n "$skip" ] && continue
  mkdir -p "$(dirname "$f")"
  cp "$SRC/$f" "$f"
done
chmod +x factory/bin/* factory/checks.sh
say "${#FILES[@]} files"

# ---- 2. gitignore ----------------------------------------------------------

# House skills: Coditas's internal references. opencode loads only their name and
# description into context (~185 tokens for both) and reads the bodies on demand,
# so they are cheap to carry and free when the repo does not use them.
if [ -d "$SRC/factory/skills" ]; then
  mkdir -p .opencode/skill
  cp -R "$SRC"/factory/skills/. .opencode/skill/
  say "house skills: $(ls .opencode/skill | tr '\n' ' ')($(find .opencode/skill -type f | wc -l | tr -d ' ') files)"
fi

echo
echo "[2/6] gitignoring what the factory creates"
touch .gitignore
added=0
for line in "${IGNORES[@]}"; do
  grep -qxF "$line" .gitignore || { printf '%s\n' "$line" >> .gitignore; added=$((added+1)); }
done
say "$added line(s) added to .gitignore"

# ---- 3. match to this repo -------------------------------------------------

echo
echo "[3/6] matching the factory to this repo"
branch="$(git symbolic-ref --short HEAD 2>/dev/null || echo main)"
python3 - "$branch" <<'PY'
import json, sys, pathlib
p = pathlib.Path("factory/config.json")
cfg = json.loads(p.read_text())
if cfg["base_branch"] != sys.argv[1]:
    cfg["base_branch"] = sys.argv[1]
    p.write_text(json.dumps(cfg, indent=2) + "\n")
    print(f"  base_branch set to {sys.argv[1]}")
else:
    print(f"  base_branch is {sys.argv[1]}")
PY

# ---- 4. checks -------------------------------------------------------------

echo
echo "[4/6] working out this repo's checks"
factory/bin/detect . --verify || die "checks.sh does not pass on $branch.
  The gate runs it for every job, so nothing can merge until it does.
  Fix factory/checks.sh (or the repo's own tests), then re-run."

# ---- 5. the queue ----------------------------------------------------------

echo
echo "[5/6] the queue"
if [ "$DO_PLAN" -eq 1 ]; then
  if [ -z "$PROBLEM" ]; then
    PROBLEM="$(factory/bin/problem find 2>/dev/null || true)"
  fi
  [ -n "$PROBLEM" ] || die "no problem statement found; pass --problem <path>"
  # A PDF is extracted to factory/problem.md first: the planner's model reads
  # text, and doing it here means no model is paid to guess at a binary.
  PROBLEM="$(factory/bin/problem text "$PROBLEM")" \
    || die "could not read $PROBLEM; convert it by hand into PROBLEM.md"
  say "planning from $PROBLEM (a model call; this takes a few minutes)"
  factory/bin/agent planner bootstrap -- \
    "Repo: $(pwd). Problem statement: $PROBLEM. Author: $(git config user.name 2>/dev/null || echo operator). Date: $(date +%F). Write $(pwd)/factory/issues.md." \
    || say "the planner failed; write factory/issues.md by hand"
else
  say "skipped (pass --plan, or run /factory-plan in opencode)"
fi

# ---- 6. verify -------------------------------------------------------------

echo
echo "[6/6] verifying"
ok=0
factory/bin/selftest    >/dev/null 2>&1 && say "ok   contract tests" || { bad "contract tests"; ok=1; }
factory/bin/issues check >/dev/null 2>&1 && say "ok   issues.md parses" || { bad "issues.md"; ok=1; }
python3 -m json.tool factory/config.json >/dev/null && \
python3 -m json.tool factory/models.json >/dev/null && say "ok   config is valid json" || ok=1

cat <<'NEXT'

Installed. In opencode, from this directory:

  /factory-plan        read the problem statement, write factory/issues.md
  (then read and edit factory/issues.md yourself)
  /factory run         run the pipeline
  /factory-status      what merged, what needs you, what it cost

Or with no agent at all, which costs nothing:

  factory/bin/run --plan
  factory/bin/run

Commit the factory on your base branch before the first run: every job
branches from origin/<base>, so the install has to be there.
NEXT
exit $ok
