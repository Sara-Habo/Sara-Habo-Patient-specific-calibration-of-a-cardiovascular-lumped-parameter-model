#!/usr/bin/env bash
# sync.sh -- bring this repository up to date with GitHub.
# Run it at the start of every session (CLAUDE.md). Safe to repeat.
set -euo pipefail
cd "$(dirname "$0")"

git pull -q --rebase --autostash               # the code and the report, from GitHub
echo "ok   in sync"
