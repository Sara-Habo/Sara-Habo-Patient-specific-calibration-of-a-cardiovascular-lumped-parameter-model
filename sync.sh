#!/usr/bin/env bash
# sync.sh -- bring this repository and the Overleaf report up to date, then pin the report here.
# Run it at the start of every session (CLAUDE.md). Safe to repeat.
set -euo pipefail
cd "$(dirname "$0")"

if git remote get-url origin >/dev/null 2>&1; then
  git pull -q --rebase --autostash             # the code, from GitHub
fi

if [ -f .gitmodules ]; then
  git submodule update -q --init               # clones the report on a fresh machine
  git submodule foreach -q 'git switch -q "$(git rev-parse --abbrev-ref origin/HEAD | sed "s#origin/##")" && git pull -q --rebase --autostash && echo "ok   $sm_path"'

  # The report moved on Overleaf (or here): record where it is now.
  if ! git diff --quiet -- report; then
    git add report
    git commit -qm "Pin the report"
    git push -q
    echo "pinned the new report version and pushed"
  fi
fi
echo "ok   in sync"
