#!/usr/bin/env bash
# The repo's checks. Exit 0 only when the branch is fit to review.
#
# The gate runs this script from the main checkout with the job's worktree as
# the working directory. Keep it fast, deterministic and non-interactive: no
# watch modes, no prompts, nothing that rewrites files.
#
# INSTALL.md replaces the line below with this project's real commands, e.g.:
#
#   npm ci --prefer-offline
#   npm run lint
#   npm run typecheck
#   npm test -- --run
#   npm run build
set -euo pipefail

# In the factory's own source repo (it carries install.sh and factory/skills/,
# an installed repo carries neither) the checks are the factory's contract
# tests. An installed repo never reaches this: detect rewrites this file.
if [ -f install.sh ] && [ -d factory/skills ] && [ -x factory/bin/selftest ]; then
  exec python3 factory/bin/selftest
fi

echo "factory/checks.sh has no checks yet. Add this repo's test, lint, typecheck and build commands." >&2
exit 1
