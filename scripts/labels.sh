#!/usr/bin/env bash
# Creates the project label set in the current repo. Safe to rerun (--force updates existing labels).
set -euo pipefail
command -v gh >/dev/null || { echo "gh CLI not found" >&2; exit 1; }
gh auth status >/dev/null 2>&1 || { echo "Run: gh auth login" >&2; exit 1; }

while IFS='|' read -r name color desc; do
  gh label create "$name" --color "$color" --description "$desc" --force
done <<'LABELS'
epic|5319e7|Feature area; stories are its sub-issues
story|a2eeef|One thing a user can do
bug|d73a4a|Something isn't working
chore|ededed|Setup, tooling, upkeep
design|f9a8d4|Design work in the design file
in progress|fbca04|Being worked on
blocked|b60205|Waiting on something
LABELS
